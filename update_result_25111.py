# -*- coding: utf-8 -*-
"""
更新第25111期开奖结果并执行复盘分析
"""

import os
import sys
from datetime import datetime
from lottery_data_manager import LotteryDataManager
from backtest_optimizer import BacktestOptimizer
from backtest_report_generator import BacktestReportGenerator

def update_and_analyze_25111():
    """更新第25111期开奖结果并执行复盘分析"""
    
    print("=" * 80)
    print("🎯 双色球第25111期开奖结果更新及复盘分析")
    print("=" * 80)
    print(f"更新时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}")
    print()
    
    # 开奖信息
    issue_number = "25111"
    draw_date = "2025-09-25"
    red_balls = [9, 14, 18, 28, 31, 33]  # 按大小排序
    blue_ball = 12
    
    print(f"📊 第{issue_number}期开奖信息:")
    print(f"   开奖日期: {draw_date}")
    print(f"   红球号码: {' '.join([f'{num:02d}' for num in red_balls])}")
    print(f"   蓝球号码: {blue_ball:02d}")
    print(f"   出球顺序: 28 31 18 09 14 33")
    print()
    
    try:
        # 1. 初始化系统
        print("📱 初始化复盘分析系统...")
        data_manager = LotteryDataManager()
        backtest_optimizer = BacktestOptimizer()
        report_generator = BacktestReportGenerator(data_manager, backtest_optimizer)
        print("✅ 系统初始化完成")
        print()
        
        # 2. 添加开奖结果到数据库
        print("💾 添加开奖结果到数据库...")
        success = data_manager.add_lottery_result(
            issue_number=issue_number,
            draw_date=draw_date,
            red_balls=red_balls,
            blue_ball=blue_ball,
            total_sales=0,  # 销售额信息可后续补充
            pool_amount=0   # 奖池金额可后续补充
        )
        
        if success:
            print(f"✅ 第{issue_number}期开奖结果已成功添加到数据库")
        else:
            print(f"❌ 添加开奖结果失败")
            return
        print()
        
        # 3. 检查是否有对应的预测记录
        print("🔍 检查预测记录...")
        
        # 如果之前有预测记录，更新准确率
        prediction_updated = backtest_optimizer.update_actual_result(issue_number, red_balls, blue_ball)
        
        if prediction_updated:
            print(f"✅ 第{issue_number}期预测准确率已更新")
            
            # 4. 执行复盘优化分析
            print("🔄 执行权重优化分析...")
            optimization_result = backtest_optimizer.optimize_weights(auto_apply=True)
            
            if optimization_result:
                suggestions = optimization_result.get('optimization_suggestions', [])
                if suggestions:
                    print(f"💡 发现 {len(suggestions)} 项优化建议:")
                    for i, suggestion in enumerate(suggestions, 1):
                        print(f"   {i}. {suggestion.get('dimension', '')}: {suggestion.get('reason', '')}")
                        print(f"      权重调整: {suggestion.get('current_weight', 0):.3f} → {suggestion.get('suggested_weight', 0):.3f}")
                else:
                    print("✅ 当前权重配置已经较为理想，无需调整")
            print()
        else:
            print(f"ℹ️  第{issue_number}期暂无对应的预测记录")
            print("💡 建议: 下次预测时系统会自动记录，以便进行复盘分析")
            print()
        
        # 5. 分析号码特征
        print("🔍 分析本期开奖号码特征:")
        
        # 大小分析
        big_numbers = [num for num in red_balls if num >= 17]
        small_numbers = [num for num in red_balls if num < 17]
        print(f"   大小分布: 大号{len(big_numbers)}个({big_numbers}) 小号{len(small_numbers)}个({small_numbers})")
        
        # 奇偶分析
        odd_numbers = [num for num in red_balls if num % 2 == 1]
        even_numbers = [num for num in red_balls if num % 2 == 0]
        print(f"   奇偶分布: 奇数{len(odd_numbers)}个({odd_numbers}) 偶数{len(even_numbers)}个({even_numbers})")
        
        # 五行分析
        wuxing_map = {
            '金': [9, 10, 21, 22, 33],
            '木': [3, 4, 15, 16, 27, 28],  
            '水': [1, 12, 13, 24, 25],
            '火': [6, 7, 18, 19, 30, 31],
            '土': [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32]
        }
        
        print(f"   五行分布:")
        for wuxing, numbers in wuxing_map.items():
            hits = [num for num in red_balls if num in numbers]
            if hits:
                print(f"     {wuxing}: {len(hits)}个({hits})")
        
        # 蓝球分析
        blue_big_small = "大号" if blue_ball >= 9 else "小号"
        blue_odd_even = "奇数" if blue_ball % 2 == 1 else "偶数"
        print(f"   蓝球特征: {blue_ball:02d} ({blue_big_small}, {blue_odd_even})")
        print()
        
        # 6. 生成最新的复盘报告
        print("📋 生成最新复盘分析报告...")
        report_path = report_generator.generate_simple_report(30)
        print(f"✅ 复盘报告已生成: {report_path}")
        print()
        
        # 7. 更新频率统计
        print("📊 更新号码频率统计...")
        frequency_data = data_manager.calculate_number_frequency(30)
        
        if frequency_data:
            red_freq = frequency_data.get('red_frequency', {})
            blue_freq = frequency_data.get('blue_frequency', {})
            
            print("最近30期热号分析:")
            if red_freq:
                red_hot = sorted(red_freq.items(), key=lambda x: x[1], reverse=True)[:6]
                print(f"   红球热号: {', '.join([f'{num:02d}({freq}次)' for num, freq in red_hot])}")
            
            if blue_freq:
                blue_hot = sorted(blue_freq.items(), key=lambda x: x[1], reverse=True)[:3]
                print(f"   蓝球热号: {', '.join([f'{num:02d}({freq}次)' for num, freq in blue_hot])}")
        print()
        
        # 8. 显示当前权重配置
        print("⚖️ 当前优化后的权重配置:")
        current_weights = backtest_optimizer.get_current_weights()
        
        print("红球权重:")
        for dim, weight in current_weights['red_weights'].items():
            print(f"   {dim}: {weight:.3f}")
        
        print("蓝球权重:")
        for dim, weight in current_weights['blue_weights'].items():
            print(f"   {dim}: {weight:.3f}")
        print()
        
        # 9. 为下一期预测做准备
        print("🎯 下期预测准备:")
        print("1. 开奖数据已更新到最新状态")
        print("2. 权重配置已根据最新表现优化")
        print("3. 系统已准备好生成下期预测")
        print("4. 建议查看复盘报告了解详细分析")
        print()
        
        print("💡 系统状态:")
        # 获取预测记录数量
        prediction_count = len(backtest_optimizer.prediction_history)
        weight_changes = len(backtest_optimizer.weights_history)
        
        print(f"   总预测记录: {prediction_count}期")
        print(f"   权重调整次数: {weight_changes}次")
        print(f"   最新开奖期号: {issue_number}")
        print(f"   数据更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        print("=" * 80)
        print("✅ 第25111期开奖结果更新及复盘分析完成！")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ 处理过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    update_and_analyze_25111()