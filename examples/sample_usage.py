#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双色球智能预测系统使用示例
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lottery_prediction.lottery_predictor import LotteryPredictor


def example_basic_prediction():
    """基本预测示例"""
    print("=== 基本预测示例 ===")
    
    # 创建预测器实例
    predictor = LotteryPredictor()
    
    # 运行预测（使用模拟数据）
    results = predictor.run_prediction()
    
    # 打印结果
    predictor.print_results(results)


def example_customized_prediction():
    """定制化预测示例"""
    print("\n=== 定制化预测示例 ===")
    
    # 创建预测器实例
    predictor = LotteryPredictor()
    
    # 用户提供的种子号码
    seed_numbers = [5, 12, 23]  # 用户认为可能出的号码
    
    print(f"用户种子号码: {seed_numbers}")
    
    # 运行预测
    results = predictor.run_prediction(seed_numbers)
    
    # 打印结果
    predictor.print_results(results)


def example_detailed_analysis():
    """详细分析示例"""
    print("\n=== 详细分析示例 ===")
    
    # 创建预测器实例
    predictor = LotteryPredictor()
    
    # 加载数据
    predictor.load_historical_data()
    
    # 计算指标
    indicators = predictor.calculate_indicators()
    
    # 构建号码池
    predictor.build_number_pools(indicators)
    
    # 宏观趋势诊断
    macro_trend = predictor.macro_trend_diagnosis()
    print(f"宏观趋势: {macro_trend}")
    
    # 微观趋势诊断
    micro_trend = predictor.micro_trend_diagnosis()
    print(f"微观趋势: {micro_trend}")
    
    # 动态加权
    weighting_result = predictor.dynamic_weighting()
    print(f"组合框架: {weighting_result['framework']}")
    
    # 生成推荐
    recommendations = predictor.generate_recommendations([7, 18])
    
    # 打印推荐结果
    print("\n推荐号码:")
    for i, rec in enumerate(recommendations, 1):
        red_str = ' '.join([f"{n:02d}" for n in rec['red']])
        print(f"  {i}. {red_str} + {rec['blue']:02d} ({rec['strategy']})")


def main():
    """主函数"""
    print("双色球智能预测系统使用示例")
    print("=" * 40)
    
    # 运行基本预测示例
    example_basic_prediction()
    
    # 运行定制化预测示例
    example_customized_prediction()
    
    # 运行详细分析示例
    example_detailed_analysis()


if __name__ == "__main__":
    main()