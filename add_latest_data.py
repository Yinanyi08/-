#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
添加最新的双色球开奖数据
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.update_data import add_single_issue

def main():
    """添加最新的开奖数据"""
    # 最新数据
    issue = 2025110
    date = "2025-09-23(二)"
    red_balls = [1, 5, 11, 14, 16, 19]
    blue_ball = 8
    
    # 数据文件路径
    json_file_path = os.path.join("data", "real_lottery_data.json")
    
    # 添加数据
    add_single_issue(json_file_path, issue, date, red_balls, blue_ball)

if __name__ == "__main__":
    main()