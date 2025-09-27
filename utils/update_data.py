#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双色球历史数据更新工具
将补充的开奖数据添加到现有JSON文件中
"""

import json
import os
import argparse
from typing import List, Dict
from datetime import datetime


def parse_new_data(data_text: str) -> List[Dict]:
    """
    解析补充的数据文本
    
    Args:
        data_text: 包含补充数据的文本
        
    Returns:
        List[Dict]: 解析后的数据列表
    """
    lines = data_text.strip().split('\n')
    new_data = []
    
    # 跳过标题行
    for line in lines[1:]:
        if not line.strip():
            continue
            
        parts = line.split('\t')
        if len(parts) < 10:
            continue
            
        # 解析各字段
        issue = int(parts[0])  # 期号
        date = parts[1].replace('（', '(').replace('）', ')')  # 开奖日期
        red_balls_str = parts[2]  # 红球号码
        blue_ball = int(parts[3])  # 蓝球号码
        
        # 解析红球号码
        red_balls = []
        for i in range(0, len(red_balls_str), 2):
            red_balls.append(int(red_balls_str[i:i+2]))
        
        # 创建记录
        record = {
            "issue": issue,
            "date": date,
            "red": red_balls,
            "blue": blue_ball
        }
        
        new_data.append(record)
    
    return new_data


def add_single_issue(json_file_path: str, issue: int, date: str, red_balls: List[int], blue_ball: int):
    """
    添加单期开奖数据
    
    Args:
        json_file_path: JSON文件路径
        issue: 期号
        date: 开奖日期
        red_balls: 红球号码列表
        blue_ball: 蓝球号码
    """
    # 读取现有数据
    if os.path.exists(json_file_path):
        with open(json_file_path, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
    else:
        existing_data = []
    
    # 创建新记录
    new_record = {
        "issue": issue,
        "date": date,
        "red": red_balls,
        "blue": blue_ball
    }
    
    # 检查是否已存在该期号
    issue_exists = False
    for i, record in enumerate(existing_data):
        if record['issue'] == issue:
            # 如果期号已存在，更新数据
            existing_data[i] = new_record
            issue_exists = True
            break
    
    # 如果期号不存在，则添加新记录
    if not issue_exists:
        existing_data.append(new_record)
    
    # 按期号排序
    existing_data.sort(key=lambda x: x['issue'])
    
    # 保存更新后的数据
    with open(json_file_path, 'w', encoding='utf-8') as f:
        json.dump(existing_data, f, ensure_ascii=False, indent=2)
    
    action = "更新" if issue_exists else "添加"
    print(f"成功{action}数据: {issue}期 ({date}): {' '.join([f'{n:02d}' for n in red_balls])} + {blue_ball:02d}")
    print(f"数据文件总共包含 {len(existing_data)} 期数据。")


def update_json_data(json_file_path: str, new_data: List[Dict]):
    """
    更新JSON数据文件
    
    Args:
        json_file_path: JSON文件路径
        new_data: 新数据列表
    """
    # 读取现有数据
    if os.path.exists(json_file_path):
        with open(json_file_path, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
    else:
        existing_data = []
    
    # 创建期号到记录的映射，便于查找重复
    issue_map = {record['issue']: record for record in existing_data}
    
    # 添加新数据，避免重复
    added_count = 0
    updated_count = 0
    for record in new_data:
        if record['issue'] not in issue_map:
            existing_data.append(record)
            issue_map[record['issue']] = record
            added_count += 1
        else:
            # 如果期号已存在，更新数据
            issue_map[record['issue']] = record
            # 找到并替换原有记录
            for i, old_record in enumerate(existing_data):
                if old_record['issue'] == record['issue']:
                    existing_data[i] = record
                    updated_count += 1
                    break
    
    # 按期号排序
    existing_data.sort(key=lambda x: x['issue'])
    
    # 保存更新后的数据
    with open(json_file_path, 'w', encoding='utf-8') as f:
        json.dump(existing_data, f, ensure_ascii=False, indent=2)
    
    print(f"数据更新完成！新增 {added_count} 期数据，更新 {updated_count} 期数据，总共 {len(existing_data)} 期数据。")
    
    # 显示最近几期数据
    print("\n最近5期数据:")
    for record in existing_data[-5:]:
        red_str = ' '.join([f"{n:02d}" for n in record['red']])
        print(f"  {record['issue']}期 ({record['date']}): {red_str} + {record['blue']:02d}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='双色球历史数据更新工具')
    parser.add_argument('--file', '-f', default='data/real_lottery_data.json', 
                        help='JSON数据文件路径 (默认: data/real_lottery_data.json)')
    parser.add_argument('--issue', '-i', type=int, help='期号')
    parser.add_argument('--date', '-d', help='开奖日期 (格式: YYYY-MM-DD)')
    parser.add_argument('--red', '-r', help='红球号码 (格式: 010203040506)')
    parser.add_argument('--blue', '-b', type=int, help='蓝球号码')
    
    args = parser.parse_args()
    
    # 如果提供了单期数据参数，则添加单期数据
    if args.issue and args.date and args.red and args.blue is not None:
        # 解析红球号码
        red_balls = []
        red_str = args.red
        for i in range(0, len(red_str), 2):
            red_balls.append(int(red_str[i:i+2]))
        
        # 添加数据
        add_single_issue(args.file, args.issue, args.date, red_balls, args.blue)
        return
    
    print("双色球历史数据更新工具")
    print("=" * 30)
    
    # 补充的数据
    new_data_text = """期号	开奖日期	开奖号码	总销售额
（元）	一等奖	二等奖	三等奖	奖池（元）	详情
红球	蓝球	注数	单注奖金
（元）	注数	单注奖金
（元）	注数	单注奖金
（元）
2025109	2025-09-21（日）	050609171831	03	398851460	12	6,182,854	190	93,383	2567	3,000	2798817511	
2025108	2025-09-18（四）	010914172233	07	359262232	5	8,303,235	129	160,040	1398	3,000	2819783316	
2025107	2025-09-16（二）	020310152533	13	352042890	3	10,000,000	144	173,697	1334	3,000	2799363828	
2025106	2025-09-14（日）	040517222630	04	383828310	8	7,761,349	265	104,201	1402	3,000	2754326369	
2025105	2025-09-11（四）	040718242628	08	357186846	5	7,802,184	160	109,460	1823	3,000	2733576679	
2025104	2025-09-09（二）	020515162432	16	348590986	2	10,000,000	138	204,798	838	3,000	2720046642	
2025103	2025-09-07（日）	131621252831	16	385480320	3	10,000,000	116	282,173	771	3,000	2655260007	
2025102	2025-09-04（四）	040916171831	07	351383918	12	5,969,509	136	106,931	2400	3,000	2587063782	
2025101	2025-09-02（二）	050809101621	05	350895240	5	8,116,321	107	182,028	1900	3,000	2615069983	
2025100	2025-08-31（日）	121617253031	16	383791808	11	7,099,632	107	269,812	1110	3,000	2597220563	
2025099	2025-08-28（四）	091115172226	14	353036232	2	10,000,000	155	193,182	1018	3,000	2588706689	
2025098	2025-08-26（二）	050813171829	02	348777356	22	5,510,882	269	52,227	3274	3,000	2518876889	
2025097	2025-08-24（日）	030516232631	14	380958632	2	10,000,000	178	161,344	921	3,000	2597968523	
2025096	2025-08-21（四）	070911121629	15	350353036	1	10,000,000	165	148,472	1273	3,000	2531810580	
2025095	2025-08-19（二）	151622232632	04	347483168	8	7,368,773	78	303,688	1751	3,000	2468316703	
2025094	2025-08-17（日）	111317192329	16	378464962	8	7,778,083	196	141,738	1167	3,000	2456203693	
2025093	2025-08-14（四）	091112242526	10	356349402	12	6,161,412	136	128,096	2241	3,000	2435085847	
2025092	2025-08-12（二）	021114172324	12	350909082	7	7,508,266	110	199,521	2335	3,000	2456759248	
2025091	2025-08-10（日）	030417192527	14	381527438	8	7,525,259	114	221,513	1482	3,000	2443475122	
2025090	2025-08-07（四）	061112212728	15	358843770	51	5,406,061	197	131,403	1623	3,000	2427919422	
2025089	2025-08-05（二）	040608183133	05	346126366	5	8,555,036	82	270,963	1309	3,000	2625969286	
2025088	2025-08-03（日）	010313182125	06	378870024	4	10,000,000	68	404,098	1049	3,000	2602087534	
2025087	2025-07-31（四）	020614152426	08	350994188	3	9,688,475	105	167,445	1642	3,000	2559651509	
2025086	2025-07-29（二）	020608101724	06	345276906	16	5,994,098	118	168,491	1660	3,000	2535971590	
2025085	2025-07-27（日）	111415182124	13	373432674	17	6,339,546	93	306,079	847	3,000	2572231246	
2025084	2025-07-24（四）	060810142433	15	350903250	6	8,609,555	120	225,597	1100	3,000	2594607446	
2025083	2025-07-22（二）	101516172729	12	352801672	8	7,106,890	145	145,302	1626	3,000	2565049782	
2025082	2025-07-20（日）	040609143233	11	378156970	4	9,506,526	120	187,771	1587	3,000	2558698192	
2025081	2025-07-17（四）	030618202328	05	353894972	6	8,415,835	149	171,938	1441	3,000	2529126398	
2025080	2025-07-15（二）	030708101619	05	350614738	13	6,390,774	180	125,556	1841	3,000	2502765112"""

    # 解析新数据
    print("正在解析补充数据...")
    new_data = parse_new_data(new_data_text)
    print(f"成功解析 {len(new_data)} 期新数据")
    
    # 更新JSON文件
    print(f"正在更新数据文件: {args.file}")
    update_json_data(args.file, new_data)


if __name__ == "__main__":
    main()