#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双色球历史数据转换工具
将CSV格式的历史开奖数据转换为系统可用的JSON格式
"""

import pandas as pd
import json
import os
from typing import List, Dict


def convert_csv_to_json(csv_file_path: str, json_file_path: str):
    """
    将CSV格式的双色球历史数据转换为JSON格式
    
    Args:
        csv_file_path: CSV文件路径
        json_file_path: 输出JSON文件路径
    """
    try:
        # 读取CSV文件
        print(f"正在读取CSV文件: {csv_file_path}")
        df = pd.read_csv(csv_file_path, encoding='utf-8')
        
        # 显示数据基本信息
        print(f"数据总期数: {len(df)}")
        print(f"数据列数: {len(df.columns)}")
        print("列名:", df.columns.tolist())
        
        # 转换数据格式
        lottery_data = []
        
        # 按期号排序（升序）
        df = df.sort_values('期号')
        
        for index, row in df.iterrows():
            # 提取红球号码
            red_balls = [
                int(row['红球1']),
                int(row['红球2']),
                int(row['红球3']),
                int(row['红球4']),
                int(row['红球5']),
                int(row['红球6'])
            ]
            
            # 提取蓝球号码
            blue_ball = int(row['蓝球'])
            
            # 提取期号和日期
            issue = int(row['期号'])
            date = row['开奖日期']
            
            # 创建记录
            record = {
                "issue": issue,
                "date": date,
                "red": red_balls,
                "blue": blue_ball
            }
            
            lottery_data.append(record)
        
        # 保存为JSON文件
        print(f"正在保存JSON文件: {json_file_path}")
        with open(json_file_path, 'w', encoding='utf-8') as f:
            json.dump(lottery_data, f, ensure_ascii=False, indent=2)
        
        print(f"数据转换完成！共转换 {len(lottery_data)} 期数据。")
        
        # 显示最后几期数据作为示例
        print("\n最近几期数据示例:")
        for record in lottery_data[-3:]:
            red_str = ' '.join([f"{n:02d}" for n in record['red']])
            print(f"  {record['issue']}期 {record['date']}: {red_str} + {record['blue']:02d}")
        
        return True
        
    except Exception as e:
        print(f"数据转换失败: {e}")
        return False


def validate_json_data(json_file_path: str) -> bool:
    """
    验证JSON数据格式是否正确
    
    Args:
        json_file_path: JSON文件路径
        
    Returns:
        bool: 数据是否有效
    """
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"JSON文件包含 {len(data)} 期数据")
        
        # 检查前几期数据
        for i, record in enumerate(data[:3]):
            print(f"第{i+1}期: {record}")
        
        return True
    except Exception as e:
        print(f"JSON数据验证失败: {e}")
        return False


def main():
    """主函数"""
    print("双色球历史数据转换工具")
    print("=" * 30)
    
    # 设置文件路径
    csv_file_path = r"D:\HuaweiMoveData\Users\张一楠\Desktop\xunlian\双色球开奖数据.csv"
    json_file_path = r"D:\HuaweiMoveData\Users\张一楠\Desktop\xunlian\lottery_prediction\data\real_lottery_data.json"
    
    # 检查CSV文件是否存在
    if not os.path.exists(csv_file_path):
        print(f"CSV文件不存在: {csv_file_path}")
        return
    
    # 转换数据
    if convert_csv_to_json(csv_file_path, json_file_path):
        print("\n数据转换成功！")
        
        # 验证生成的JSON数据
        print("\n验证JSON数据:")
        validate_json_data(json_file_path)
    else:
        print("\n数据转换失败！")


if __name__ == "__main__":
    main()