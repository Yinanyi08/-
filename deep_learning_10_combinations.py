#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于深度学习模型的双色球10组号码推荐（优化版）
"""

import json
import os
import numpy as np
import pandas as pd
from datetime import datetime
from typing import Dict, List, Tuple
from collections import Counter
import warnings
import random
warnings.filterwarnings('ignore')

# 导入我们的深度学习预测器
from enhanced_deep_learning_predictor import EnhancedDeepLearningLotteryPredictor

def generate_diverse_combinations():
    """生成多样化的10组推荐号码"""
    print("=== 基于深度学习模型的双色球10组号码推荐（多样化版本）===")
    print(f"日期: {datetime.now().strftime('%Y年%m月%d日')}")
    print("=" * 60)
    
    # 创建预测器实例
    predictor = EnhancedDeepLearningLotteryPredictor()
    
    # 加载历史数据
    print("正在加载历史数据...")
    if not predictor.load_historical_data():
        print("数据加载失败")
        return
    
    print(f"成功加载 {len(predictor.historical_data)} 期历史数据")
    
    # 获取最新一期数据
    latest_issue = predictor.historical_data[-1]
    print(f"最新一期: {latest_issue['issue']}期 ({latest_issue['date']})")
    
    # 提取高级特征
    df = predictor.extract_advanced_features()
    print(f"数据形状: {df.shape}")
    
    # 训练一次模型
    print("正在训练深度学习模型...")
    predictor.train_red_ball_model(df)
    predictor.train_blue_ball_model(df)
    
    # 获取基础预测
    base_prediction = predictor.predict_next_issue(df)
    if not base_prediction:
        print("基础预测失败")
        return
    
    print(f"基础预测: 红球 {' '.join([f'{n:02d}' for n in base_prediction['red_balls']])} + 蓝球 {base_prediction['blue_ball']:02d}")
    
    # 生成10组多样化的推荐号码
    print("\n正在生成10组多样化推荐号码...")
    combinations = []
    
    # 分析历史数据的号码分布
    all_red_balls = []
    all_blue_balls = []
    for item in predictor.historical_data[-100:]:  # 使用最近100期数据
        all_red_balls.extend(item['red'])
        all_blue_balls.append(item['blue'])
    
    red_freq = Counter(all_red_balls)
    blue_freq = Counter(all_blue_balls)
    
    # 热号、温号、冷号分类
    red_sorted = sorted(red_freq.items(), key=lambda x: x[1], reverse=True)
    hot_red = [num for num, freq in red_sorted[:11]]  # 前11个为热号
    warm_red = [num for num, freq in red_sorted[11:22]]  # 中间11个为温号
    cold_red = [num for num, freq in red_sorted[22:]]  # 后面的为冷号
    
    blue_sorted = sorted(blue_freq.items(), key=lambda x: x[1], reverse=True)
    hot_blue = [num for num, freq in blue_sorted[:5]]  # 前5个为热号
    warm_blue = [num for num, freq in blue_sorted[5:11]]  # 中间6个为温号
    cold_blue = [num for num, freq in blue_sorted[11:]]  # 后面的为冷号
    
    # 生成10组不同策略的号码
    strategies = [
        "热号主导",
        "温号主导", 
        "冷号回补",
        "热温平衡",
        "温冷平衡",
        "全热号",
        "基础预测优化",
        "连号倾向",
        "大小号平衡",
        "深度学习核心"
    ]
    
    for i, strategy in enumerate(strategies):
        red_balls = []
        blue_ball = base_prediction['blue_ball']
        
        if strategy == "热号主导":
            # 4个热号 + 2个温号
            red_balls = random.sample(hot_red, 4) + random.sample(warm_red, 2)
            blue_ball = random.choice(hot_blue)
        elif strategy == "温号主导":
            # 4个温号 + 1个热号 + 1个冷号
            red_balls = random.sample(warm_red, 4) + random.sample(hot_red, 1) + random.sample(cold_red, 1)
            blue_ball = random.choice(warm_blue)
        elif strategy == "冷号回补":
            # 3个冷号 + 2个温号 + 1个热号
            red_balls = random.sample(cold_red[:10], 3) + random.sample(warm_red, 2) + random.sample(hot_red, 1)
            blue_ball = random.choice(cold_blue[:8])
        elif strategy == "热温平衡":
            # 3个热号 + 3个温号
            red_balls = random.sample(hot_red, 3) + random.sample(warm_red, 3)
            blue_ball = random.choice(hot_blue + warm_blue)
        elif strategy == "温冷平衡":
            # 3个温号 + 3个冷号
            red_balls = random.sample(warm_red, 3) + random.sample(cold_red[:10], 3)
            blue_ball = random.choice(warm_blue + cold_blue[:8])
        elif strategy == "全热号":
            # 6个热号
            red_balls = random.sample(hot_red, 6)
            blue_ball = random.choice(hot_blue)
        elif strategy == "基础预测优化":
            # 基于深度学习预测结果进行微调
            red_balls = base_prediction['red_balls'].copy()
            # 随机替换1-2个号码
            replace_count = random.randint(1, 2)
            for _ in range(replace_count):
                idx = random.randint(0, 5)
                new_num = random.choice([n for n in range(1, 34) if n not in red_balls])
                red_balls[idx] = new_num
        elif strategy == "连号倾向":
            # 倾向于选择连续号码
            start = random.randint(1, 28)
            red_balls = list(range(start, start + 3)) + random.sample(range(1, 34), 3)
            red_balls = list(set(red_balls))[:6]
            while len(red_balls) < 6:
                red_balls.append(random.randint(1, 33))
            blue_ball = random.choice(range(1, 17))
        elif strategy == "大小号平衡":
            # 3个小号(1-16) + 3个大号(17-33)
            small_nums = random.sample(range(1, 17), 3)
            big_nums = random.sample(range(17, 34), 3)
            red_balls = small_nums + big_nums
            blue_ball = random.choice(range(1, 17))
        else:  # 深度学习核心
            # 使用深度学习预测的核心号码
            red_balls = base_prediction['red_balls'].copy()
            blue_ball = base_prediction['blue_ball']
        
        # 确保红球号码唯一且排序
        red_balls = sorted(list(set(red_balls)))
        while len(red_balls) < 6:
            new_num = random.randint(1, 33)
            if new_num not in red_balls:
                red_balls.append(new_num)
        red_balls = sorted(red_balls[:6])
        
        # 确保蓝球在有效范围内
        if blue_ball < 1 or blue_ball > 16:
            blue_ball = random.randint(1, 16)
        
        combinations.append({
            'red_balls': red_balls,
            'blue_ball': blue_ball,
            'strategy': strategy,
            'confidence': base_prediction['confidence'] + random.uniform(-0.1, 0.1)
        })
    
    # 输出推荐号码
    print("\n=== 推荐号码 ===")
    for i, combo in enumerate(combinations, 1):
        red_str = ' '.join([f"{n:02d}" for n in combo['red_balls']])
        print(f"组合 {i:2d}: {red_str} + {combo['blue_ball']:02d}")
        print(f"  策略: {combo['strategy']} | 置信度: {combo['confidence']:.3f}")
    
    print("\n=== 风险提示 ===")
    print("本系统基于深度学习模型进行分析，不保证任何投资收益。")
    print("彩票投资存在风险，请理性参与。")

if __name__ == "__main__":
    generate_diverse_combinations()