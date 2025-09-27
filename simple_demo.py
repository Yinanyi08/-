# -*- coding: utf-8 -*-
"""
复盘优化系统简化演示
"""

import os
import json
from datetime import datetime
from backtest_optimizer import BacktestOptimizer
from lottery_data_manager import LotteryDataManager
from backtest_report_generator import BacktestReportGenerator

def simple_demo():
    """简化演示"""
    print("=" * 80)
    print("🎯 双色球预测系统复盘优化演示")
    print("=" * 80)
    print(f"启动时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}")
    print()
    
    try:
        # 1. 初始化系统
        print("📱 正在初始化复盘优化系统...")
        data_manager = LotteryDataManager()
        backtest_optimizer = BacktestOptimizer()
        report_generator = BacktestReportGenerator(data_manager, backtest_optimizer)
        print("✅ 系统初始化完成")
        print()
        
        # 2. 模拟添加一些测试数据
        print("📊 添加测试数据...")
        
        # 添加开奖结果
        test_results = [
            {
                'issue_number': '2024001',
                'draw_date': '2024-01-02',
                'red_balls': [3, 7, 12, 18, 25, 32],
                'blue_ball': 8
            },
            {
                'issue_number': '2024002', 
                'draw_date': '2024-01-04',
                'red_balls': [1, 9, 15, 21, 28, 33],
                'blue_ball': 12
            }
        ]
        
        success_count = data_manager.batch_add_lottery_results(test_results)
        print(f"✅ 已添加 {success_count} 条开奖数据")
        
        # 添加预测记录
        test_predictions = [
            {
                'issue_number': '2024001',
                'strategy': '六维融合核心策略',
                'red_balls': [3, 12, 18, 22, 25, 30],
                'blue_ball': 8,
                'weights': {'red_weights': {'miss_data': 0.25}, 'blue_weights': {'miss_data': 0.50}}
            },
            {
                'issue_number': '2024002',
                'strategy': '六维融合平衡策略', 
                'red_balls': [1, 9, 16, 21, 27, 33],
                'blue_ball': 15,
                'weights': {'red_weights': {'miss_data': 0.25}, 'blue_weights': {'miss_data': 0.50}}
            }
        ]
        
        for pred in test_predictions:
            data_manager.add_prediction_record(
                pred['issue_number'],
                pred['strategy'],
                pred['red_balls'],
                pred['blue_ball'],
                pred['weights']
            )
        
        print("✅ 已添加预测记录")
        print()
        
        # 3. 更新预测准确率
        print("🎯 计算预测准确率...")
        for i, pred in enumerate(test_predictions):
            actual_result = test_results[i]
            data_manager.update_prediction_accuracy(
                pred['issue_number'],
                pred['strategy'],
                actual_result['red_balls'],
                actual_result['blue_ball']
            )
        print("✅ 预测准确率计算完成")
        print()
        
        # 4. 获取统计数据
        print("📊 获取统计数据...")
        stats = data_manager.get_prediction_accuracy_stats(10)
        
        if stats:
            overall = stats.get('overall', {})
            print(f"   总预测次数: {overall.get('total_predictions', 0)}")
            print(f"   平均红球命中: {overall.get('avg_red_hits', 0):.2f}个")
            print(f"   平均蓝球命中: {overall.get('avg_blue_hits', 0):.2f}个")
            print(f"   平均总得分: {overall.get('avg_total_score', 0):.1f}分")
            print(f"   蓝球命中率: {overall.get('blue_hit_rate', 0):.1%}")
        print()
        
        # 5. 演示复盘优化
        print("🔄 演示复盘优化...")
        
        # 模拟预测记录
        prediction_data = {
            'issue_number': '2024003',
            'combinations': [
                {
                    'strategy': '六维融合核心策略',
                    'red_balls': [5, 11, 16, 22, 27, 30],
                    'blue_ball': 6
                },
                {
                    'strategy': '六维融合平衡策略',
                    'red_balls': [2, 8, 14, 20, 26, 32],
                    'blue_ball': 13
                }
            ]
        }
        
        # 记录预测
        backtest_optimizer.record_prediction_result(prediction_data)
        
        # 模拟更新开奖结果
        backtest_optimizer.update_actual_result('2024003', [5, 16, 22, 24, 27, 31], 6)
        
        print("✅ 复盘优化演示完成")
        print()
        
        # 6. 权重优化分析
        print("⚖️ 权重优化分析...")
        optimization_result = backtest_optimizer.optimize_weights(auto_apply=False)
        
        if optimization_result:
            suggestions = optimization_result.get('optimization_suggestions', [])
            if suggestions:
                print(f"发现 {len(suggestions)} 项优化建议：")
                for suggestion in suggestions[:3]:
                    print(f"  - {suggestion.get('dimension', '')}: {suggestion.get('reason', '')}")
            else:
                print("当前权重配置已经较为理想")
        print()
        
        # 7. 生成复盘报告
        print("📋 生成复盘报告...")
        report_path = report_generator.generate_simple_report(10)
        print(f"✅ 复盘报告已生成: {report_path}")
        
        # 显示报告内容预览
        if os.path.exists(report_path):
            with open(report_path, 'r', encoding='utf-8') as f:
                content = f.read()
            print("\n📄 报告内容预览:")
            print("-" * 60)
            print(content[:500] + "..." if len(content) > 500 else content)
            print("-" * 60)
        print()
        
        # 8. 导出数据
        print("📥 导出数据...")
        export_success = data_manager.export_data_to_csv()
        if export_success:
            print("✅ 数据导出成功")
        else:
            print("❌ 数据导出失败")
        print()
        
        # 9. 显示当前系统状态
        print("📊 系统状态总览:")
        current_weights = backtest_optimizer.get_current_weights()
        print("当前权重配置:")
        print("红球权重:")
        for dim, weight in current_weights['red_weights'].items():
            print(f"  {dim}: {weight:.3f}")
        print("蓝球权重:")
        for dim, weight in current_weights['blue_weights'].items():
            print(f"  {dim}: {weight:.3f}")
        print()
        
        print("💡 功能特点:")
        print("✅ 自动记录预测结果和开奖数据")
        print("✅ 计算多维度预测准确率") 
        print("✅ 智能分析权重有效性")
        print("✅ 自动优化权重配置")
        print("✅ 生成详细复盘报告")
        print("✅ 可视化数据分析")
        print()
        
        print("🎯 使用建议:")
        print("1. 每期预测后及时记录结果")
        print("2. 开奖后立即更新实际数据")
        print("3. 定期查看复盘报告")
        print("4. 根据优化建议调整策略")
        print("5. 持续积累数据提高准确性")
        print()
        
        print("=" * 80)
        print("✅ 复盘优化系统演示完成！")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    simple_demo()