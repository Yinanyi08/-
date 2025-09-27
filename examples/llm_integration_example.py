#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
本地大模型集成示例
演示如何将双色球预测系统与本地大模型结合使用
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lottery_prediction.enhanced_predictor import EnhancedLotteryPredictor
from lottery_prediction.integrations.llm_integration import LLMIntegrator


def check_llm_availability():
    """检查本地大模型可用性"""
    print("检查本地大模型可用性...")
    integrator = LLMIntegrator()
    
    if integrator.check_ollama_status():
        print("✓ Ollama服务运行正常")
        return True
    else:
        print("✗ Ollama服务不可用")
        print("请确保已安装并启动Ollama服务")
        print("访问 https://ollama.ai/ 获取安装指南")
        return False


def run_traditional_prediction():
    """运行传统预测模式"""
    print("\n=== 传统预测模式 ===")
    from lottery_prediction.lottery_predictor import LotteryPredictor
    
    predictor = LotteryPredictor()
    if predictor.load_historical_data():
        results = predictor.run_prediction()
        predictor.print_results(results)
    else:
        print("数据加载失败")


def run_enhanced_prediction():
    """运行增强版预测（集成大模型）"""
    print("\n=== 增强版预测模式 ===")
    
    # 创建增强版预测器
    enhanced_predictor = EnhancedLotteryPredictor("llama3")
    
    # 加载数据
    if not enhanced_predictor.load_historical_data():
        print("数据加载失败")
        return
    
    # 运行增强版预测
    print("正在运行增强版预测...")
    results = enhanced_predictor.run_enhanced_prediction()
    
    # 打印结果
    enhanced_predictor.print_enhanced_results(results)
    
    return enhanced_predictor, results


def demonstrate_interactive_analysis(enhanced_predictor):
    """演示交互式分析功能"""
    print("\n=== 交互式分析演示 ===")
    
    questions = [
        "基于当前趋势分析，您认为下一期应该关注哪些号码特征？",
        "红球号码池分布是否合理？有什么优化建议？",
        "如何平衡冷号和热号的选择策略？"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n问题 {i}: {question}")
        answer = enhanced_predictor.interactive_analysis(question)
        print(f"分析结果: {answer}")


def demonstrate_post_draw_review(enhanced_predictor):
    """演示开奖后复盘功能"""
    print("\n=== 开奖后复盘演示 ===")
    
    # 模拟最新开奖结果
    latest_draw = {
        "issue": 2025109,
        "date": "2025-09-21(日)",
        "red": [5, 6, 9, 17, 18, 31],
        "blue": 3
    }
    
    print(f"模拟最新开奖结果: {latest_draw['issue']}期")
    red_str = ' '.join([f"{n:02d}" for n in latest_draw['red']])
    print(f"红球: {red_str} + 蓝球: {latest_draw['blue']:02d}")
    
    # 进行复盘分析
    review_result = enhanced_predictor.post_draw_review(latest_draw)
    
    if "error" not in review_result:
        print("\n复盘分析结果:")
        print(review_result["post_draw_analysis"])
    else:
        print(f"复盘失败: {review_result['error']}")


def demonstrate_strategy_optimization(enhanced_predictor):
    """演示策略优化功能"""
    print("\n=== 策略优化建议 ===")
    
    optimization_suggestion = enhanced_predictor.optimize_strategy_based_on_reviews()
    print(optimization_suggestion)


def main():
    """主函数"""
    print("双色球预测系统与本地大模型集成演示")
    print("=" * 40)
    
    # 检查大模型可用性
    if not check_llm_availability():
        print("\n切换到传统预测模式...")
        run_traditional_prediction()
        return
    
    # 运行增强版预测
    result = run_enhanced_prediction()
    if result is None:
        return
        
    enhanced_predictor, _ = result
    
    # 演示交互式分析
    demonstrate_interactive_analysis(enhanced_predictor)
    
    # 演示开奖后复盘
    demonstrate_post_draw_review(enhanced_predictor)
    
    # 演示策略优化
    demonstrate_strategy_optimization(enhanced_predictor)
    
    # 保存分析记录
    enhanced_predictor.save_analysis_record()
    
    print("\n=== 演示完成 ===")
    print("增强版双色球预测系统已成功集成本地大模型功能")
    print("系统现在支持：")
    print("1. 传统统计分析 + 大模型深度分析")
    print("2. 交互式问答分析")
    print("3. 开奖后自动复盘")
    print("4. 基于历史复盘的策略优化")


if __name__ == "__main__":
    main()