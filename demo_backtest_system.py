# -*- coding: utf-8 -*-
"""
复盘优化系统演示程序
展示如何使用复盘优化功能
"""

import os
import sys
from datetime import datetime
from miss_enhanced_predictor import MissDataEnhancedPredictor
from lottery_data_manager import LotteryDataManager
from backtest_optimizer import BacktestOptimizer
from weight_optimizer import IntelligentWeightOptimizer
from backtest_report_generator import BacktestReportGenerator

def demo_backtest_system():
    """演示复盘优化系统"""
    print("=" * 80)
    print("🎯 双色球预测系统复盘优化演示")
    print("=" * 80)
    print(f"启动时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}")
    print()
    
    try:
        # 1. 初始化系统
        print("📱 正在初始化复盘优化系统...")
        predictor = MissDataEnhancedPredictor()
        print("✅ 系统初始化完成")
        print()
        
        # 2. 生成预测
        print("🎯 生成预测号码...")
        combinations = predictor.generate_enhanced_combinations()
        print(f"✅ 已生成 {len(combinations)} 组预测号码")
        print()
        
        # 3. 模拟开奖结果更新
        print("📊 模拟开奖结果更新...")
        # 使用第一组预测的期号
        if combinations:
            # 模拟开奖结果（实际中应该从官方网站获取）
            mock_red_balls = [3, 12, 18, 22, 25, 30]
            mock_blue_ball = 8
            
            # 获取期号（这里需要生成一个期号）
            issue_number = predictor._generate_next_issue_number()
            
            print(f"模拟开奖结果: {' '.join([f'{num:02d}' for num in mock_red_balls])} + {mock_blue_ball:02d}")
            
            # 更新开奖结果
            success = predictor.update_actual_result(issue_number, mock_red_balls, mock_blue_ball)
            
            if success:
                print("✅ 开奖结果已更新，复盘分析完成")
            else:
                print("❌ 开奖结果更新失败")
        print()
        
        # 4. 生成复盘报告
        print("📋 生成复盘分析报告...")
        report_path = predictor.generate_backtest_report(periods=20)
        print(f"✅ 复盘报告已生成: {report_path}")
        print()
        
        # 5. 演示智能权重优化（如果有足够数据）
        print("🤖 尝试智能权重优化...")
        optimization_result = predictor.run_intelligent_optimization()
        
        if optimization_result:
            print("✅ 智能优化完成")
            print(f"最佳方法: {optimization_result.get('best_method', 'Unknown')}")
            print(f"最佳得分: {optimization_result.get('best_score', 0):.3f}")
        else:
            print("ℹ️  智能优化需要更多历史数据")
        print()
        
        # 6. 显示当前权重配置
        print("⚖️ 当前权重配置:")
        current_weights = predictor.optimized_weights
        print("红球权重:")
        for dim, weight in current_weights['red_weights'].items():
            print(f"  {dim}: {weight:.3f}")
        print("蓝球权重:")
        for dim, weight in current_weights['blue_weights'].items():
            print(f"  {dim}: {weight:.3f}")
        print()
        
        # 7. 系统使用提示
        print("💡 使用提示:")
        print("1. 每次预测后，请及时更新实际开奖结果进行复盘")
        print("2. 系统会自动根据预测效果调整权重配置")
        print("3. 可以定期运行智能优化以获得更好的预测效果")
        print("4. 复盘报告提供详细的预测分析和改进建议")
        print()
        
        # 8. 启动可视化界面提示
        print("🖥️  可视化界面:")
        print("运行以下命令启动可视化复盘分析界面:")
        print("streamlit run backtest_dashboard.py")
        print()
        
        print("=" * 80)
        print("✅ 复盘优化系统演示完成！")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {str(e)}")
        import traceback
        traceback.print_exc()

def interactive_demo():
    """交互式演示"""
    print("🎮 交互式复盘优化演示")
    print("请选择要演示的功能:")
    print("1. 生成预测并记录")
    print("2. 更新开奖结果")
    print("3. 执行权重优化")
    print("4. 生成复盘报告")
    print("5. 运行完整演示")
    print("0. 退出")
    
    try:
        predictor = MissDataEnhancedPredictor()
        
        while True:
            choice = input("\n请输入选择 (0-5): ").strip()
            
            if choice == "0":
                print("👋 再见！")
                break
            elif choice == "1":
                print("\n🎯 生成预测...")
                combinations = predictor.generate_enhanced_combinations()
                print(f"已生成 {len(combinations)} 组预测")
            elif choice == "2":
                issue = input("请输入期号: ").strip()
                red_input = input("请输入红球(用空格分隔): ").strip()
                blue_input = input("请输入蓝球: ").strip()
                
                try:
                    red_balls = [int(x) for x in red_input.split()]
                    blue_ball = int(blue_input)
                    
                    if len(red_balls) == 6 and 1 <= blue_ball <= 16:
                        success = predictor.update_actual_result(issue, red_balls, blue_ball)
                        if success:
                            print("✅ 开奖结果已更新")
                        else:
                            print("❌ 更新失败")
                    else:
                        print("❌ 输入格式错误")
                except ValueError:
                    print("❌ 输入格式错误")
            elif choice == "3":
                print("\n🔄 执行权重优化...")
                result = predictor.perform_weight_optimization()
                if result:
                    print("✅ 权重优化完成")
                else:
                    print("❌ 优化失败或无需调整")
            elif choice == "4":
                periods = input("分析期数 (默认30): ").strip()
                periods = int(periods) if periods.isdigit() else 30
                
                print(f"\n📋 生成复盘报告（{periods}期）...")
                report_path = predictor.generate_backtest_report(periods)
                print(f"报告已生成: {report_path}")
            elif choice == "5":
                demo_backtest_system()
            else:
                print("❌ 无效选择，请重新输入")
                
    except KeyboardInterrupt:
        print("\n👋 程序被用户中断")
    except Exception as e:
        print(f"\n❌ 出现错误: {str(e)}")

def main():
    """主函数"""
    print("欢迎使用双色球预测系统复盘优化演示！")
    print()
    
    # 检查是否传入参数
    if len(sys.argv) > 1:
        if sys.argv[1] == "--interactive":
            interactive_demo()
        elif sys.argv[1] == "--help":
            print("使用方法:")
            print("python demo_backtest_system.py              # 运行完整演示")
            print("python demo_backtest_system.py --interactive # 交互式演示")
            print("python demo_backtest_system.py --help        # 显示帮助")
        else:
            print("未知参数，使用 --help 查看帮助")
    else:
        demo_backtest_system()

if __name__ == "__main__":
    main()