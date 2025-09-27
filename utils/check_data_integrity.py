#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双色球历史数据完整性检查工具
"""

import json
import os
from typing import List, Dict


def check_data_integrity(json_file_path: str) -> bool:
    """
    检查数据完整性
    
    Args:
        json_file_path: JSON文件路径
        
    Returns:
        bool: 数据是否完整
    """
    try:
        # 读取数据
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"数据文件包含 {len(data)} 期数据")
        
        # 检查数据是否按期号排序
        issues = [record['issue'] for record in data]
        if issues == sorted(issues):
            print("✓ 数据按期号正确排序")
        else:
            print("✗ 数据未按期号排序")
            return False
        
        # 检查是否有重复期号
        unique_issues = set(issues)
        if len(unique_issues) == len(issues):
            print("✓ 无重复期号")
        else:
            print("✗ 存在重复期号")
            return False
        
        # 检查每期数据格式
        for record in data:
            # 检查必需字段
            required_fields = ['issue', 'date', 'red', 'blue']
            for field in required_fields:
                if field not in record:
                    print(f"✗ 缺少字段: {field}")
                    return False
            
            # 检查红球号码
            if not isinstance(record['red'], list) or len(record['red']) != 6:
                print(f"✗ 红球号码格式错误: 期号 {record['issue']}")
                return False
            
            # 检查号码范围
            for ball in record['red']:
                if not isinstance(ball, int) or ball < 1 or ball > 33:
                    print(f"✗ 红球号码超出范围: 期号 {record['issue']}, 号码 {ball}")
                    return False
            
            # 检查蓝球号码
            if not isinstance(record['blue'], int) or record['blue'] < 1 or record['blue'] > 16:
                print(f"✗ 蓝球号码超出范围: 期号 {record['issue']}, 号码 {record['blue']}")
                return False
        
        print("✓ 所有数据格式正确")
        
        # 显示最新5期数据
        print("\n最新5期数据:")
        for record in data[-5:]:
            red_str = ' '.join([f"{n:02d}" for n in record['red']])
            print(f"  {record['issue']}期 ({record['date']}): {red_str} + {record['blue']:02d}")
        
        return True
        
    except Exception as e:
        print(f"数据完整性检查失败: {e}")
        return False


def main():
    """主函数"""
    print("双色球历史数据完整性检查工具")
    print("=" * 30)
    
    # 检查数据文件
    json_file_path = r"D:\HuaweiMoveData\Users\张一楠\Desktop\xunlian\lottery_prediction\data\real_lottery_data.json"
    print(f"正在检查数据文件: {json_file_path}")
    
    if check_data_integrity(json_file_path):
        print("\n✓ 数据完整性检查通过")
    else:
        print("\n✗ 数据完整性检查失败")


if __name__ == "__main__":
    main()