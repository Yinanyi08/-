#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
检查最新的双色球开奖数据
"""

import json
import os

def check_latest_data():
    """检查最新的开奖数据"""
    json_file_path = os.path.join("data", "real_lottery_data.json")
    
    # 读取现有数据
    if os.path.exists(json_file_path):
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print("双色球最新5期开奖数据:")
        print("=" * 50)
        for record in data[-5:]:
            red_str = ' '.join([f"{n:02d}" for n in record['red']])
            print(f"  {record['issue']}期 ({record['date']}): {red_str} + {record['blue']:02d}")
        
        print(f"\n总共 {len(data)} 期数据")
        print(f"最新期号: {data[-1]['issue']}")
        print(f"最新开奖日期: {data[-1]['date']}")
    else:
        print(f"数据文件不存在: {json_file_path}")

if __name__ == "__main__":
    check_latest_data()