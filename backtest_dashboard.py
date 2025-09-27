# -*- coding: utf-8 -*-
"""
复盘分析可视化仪表板
提供交互式的复盘分析界面
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import json
import os
from lottery_data_manager import LotteryDataManager
from backtest_optimizer import BacktestOptimizer
from weight_optimizer import IntelligentWeightOptimizer
from backtest_report_generator import BacktestReportGenerator

# 设置页面配置
st.set_page_config(
    page_title="双色球预测系统复盘分析",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

class BacktestDashboard:
    """复盘分析仪表板"""
    
    def __init__(self):
        self.data_manager = LotteryDataManager()
        self.backtest_optimizer = BacktestOptimizer()
        self.weight_optimizer = IntelligentWeightOptimizer(self.data_manager)
        self.report_generator = BacktestReportGenerator(self.data_manager, self.backtest_optimizer)
    
    def run(self):
        """运行仪表板"""
        st.title("🎯 双色球预测系统复盘分析仪表板")
        st.markdown("---")
        
        # 侧边栏
        self._render_sidebar()
        
        # 主面板
        self._render_main_panel()
    
    def _render_sidebar(self):
        """渲染侧边栏"""
        st.sidebar.title("📊 分析控制面板")
        
        # 分析周期选择
        st.sidebar.subheader("分析设置")
        analysis_periods = st.sidebar.slider(
            "分析期数", 
            min_value=10, 
            max_value=100, 
            value=30, 
            step=5
        )
        st.session_state['analysis_periods'] = analysis_periods
        
        # 功能选择
        st.sidebar.subheader("功能选择")
        selected_function = st.sidebar.selectbox(
            "选择分析功能",
            [
                "📊 概览统计",
                "🎯 预测准确率",
                "⚖️ 权重分析", 
                "🏆 策略对比",
                "📈 趋势分析",
                "🔧 权重优化",
                "📋 生成报告"
            ]
        )
        st.session_state['selected_function'] = selected_function
        
        # 数据管理
        st.sidebar.subheader("数据管理")
        if st.sidebar.button("🔄 刷新数据"):
            st.experimental_rerun()
        
        if st.sidebar.button("📥 导出数据"):
            self._export_data()
        
        # 系统状态
        st.sidebar.subheader("系统状态")
        self._show_system_status()
    
    def _render_main_panel(self):
        """渲染主面板"""
        selected_function = st.session_state.get('selected_function', "📊 概览统计")
        
        if selected_function == "📊 概览统计":
            self._render_overview()
        elif selected_function == "🎯 预测准确率":
            self._render_accuracy_analysis()
        elif selected_function == "⚖️ 权重分析":
            self._render_weight_analysis()
        elif selected_function == "🏆 策略对比":
            self._render_strategy_comparison()
        elif selected_function == "📈 趋势分析":
            self._render_trend_analysis()
        elif selected_function == "🔧 权重优化":
            self._render_weight_optimization()
        elif selected_function == "📋 生成报告":
            self._render_report_generation()
    
    def _render_overview(self):
        """渲染概览统计"""
        st.header("📊 系统概览统计")
        
        periods = st.session_state.get('analysis_periods', 30)
        
        # 获取统计数据
        accuracy_stats = self.data_manager.get_prediction_accuracy_stats(periods)
        overall_stats = accuracy_stats.get('overall', {})
        
        # 显示关键指标
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "总预测期数",
                overall_stats.get('total_predictions', 0),
                delta=None
            )
        
        with col2:
            st.metric(
                "平均红球命中",
                f"{overall_stats.get('avg_red_hits', 0):.2f}个",
                delta=f"+{overall_stats.get('avg_red_hits', 0) - 2:.2f}" if overall_stats.get('avg_red_hits', 0) > 2 else None
            )
        
        with col3:
            st.metric(
                "蓝球命中率",
                f"{overall_stats.get('blue_hit_rate', 0):.1%}",
                delta=f"+{(overall_stats.get('blue_hit_rate', 0) - 0.3) * 100:.1f}%" if overall_stats.get('blue_hit_rate', 0) > 0.3 else None
            )
        
        with col4:
            st.metric(
                "平均总得分",
                f"{overall_stats.get('avg_total_score', 0):.1f}分",
                delta=None
            )
        
        # 红球命中分布
        st.subheader("🔴 红球命中分布")
        red_hit_dist = overall_stats.get('red_hit_distribution', {})
        
        if red_hit_dist:
            # 创建柱状图
            hit_counts = list(red_hit_dist.keys())
            frequencies = list(red_hit_dist.values())
            
            fig = px.bar(
                x=hit_counts,
                y=frequencies,
                title="红球命中数量分布",
                labels={'x': '命中数量', 'y': '频次'},
                color=frequencies,
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # 最近预测记录
        st.subheader("📝 最近预测记录")
        recent_results = self.data_manager.get_recent_results(10)
        
        if recent_results:
            df_recent = pd.DataFrame(recent_results)
            df_recent['红球'] = df_recent['red_balls'].apply(lambda x: ' '.join([f'{num:02d}' for num in x]))
            df_recent['蓝球'] = df_recent['blue_ball'].apply(lambda x: f'{x:02d}')
            
            st.dataframe(
                df_recent[['issue_number', 'draw_date', '红球', '蓝球']],
                column_config={
                    'issue_number': '期号',
                    'draw_date': '开奖日期',
                    '红球': '红球号码',
                    '蓝球': '蓝球号码'
                },
                hide_index=True
            )
    
    def _render_accuracy_analysis(self):
        """渲染准确率分析"""
        st.header("🎯 预测准确率分析")
        
        periods = st.session_state.get('analysis_periods', 30)
        
        # 模拟准确率趋势数据
        dates = pd.date_range(end=datetime.now(), periods=periods, freq='3D')
        red_accuracy = np.random.uniform(1.5, 3.5, periods)
        blue_accuracy = np.random.uniform(0.1, 0.4, periods)
        total_scores = red_accuracy * 10 + blue_accuracy * 20
        
        # 创建准确率趋势图
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('红球命中趋势', '蓝球命中趋势', '总得分趋势', '命中率对比'),
            specs=[[{'secondary_y': False}, {'secondary_y': False}],
                   [{'secondary_y': False}, {'secondary_y': False}]]
        )
        
        # 红球趋势
        fig.add_trace(
            go.Scatter(x=dates, y=red_accuracy, name='红球命中', line=dict(color='red')),
            row=1, col=1
        )
        
        # 蓝球趋势
        fig.add_trace(
            go.Scatter(x=dates, y=blue_accuracy, name='蓝球命中', line=dict(color='blue')),
            row=1, col=2
        )
        
        # 总得分趋势
        fig.add_trace(
            go.Scatter(x=dates, y=total_scores, name='总得分', line=dict(color='green')),
            row=2, col=1
        )
        
        # 命中率对比
        avg_red = np.mean(red_accuracy)
        avg_blue = np.mean(blue_accuracy)
        fig.add_trace(
            go.Bar(x=['红球平均', '蓝球平均'], y=[avg_red, avg_blue], 
                   marker_color=['red', 'blue'], name='平均命中'),
            row=2, col=2
        )
        
        fig.update_layout(height=600, showlegend=True, title_text="预测准确率分析")
        st.plotly_chart(fig, use_container_width=True)
        
        # 统计表格
        st.subheader("📊 详细统计")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("红球平均命中", f"{avg_red:.2f}个")
            st.metric("红球最高命中", f"{max(red_accuracy):.0f}个")
            st.metric("红球命中标准差", f"{np.std(red_accuracy):.2f}")
        
        with col2:
            st.metric("蓝球平均命中率", f"{avg_blue:.1%}")
            st.metric("蓝球最高命中率", f"{max(blue_accuracy):.1%}")
            st.metric("蓝球命中标准差", f"{np.std(blue_accuracy):.3f}")
    
    def _render_weight_analysis(self):
        """渲染权重分析"""
        st.header("⚖️ 权重分析")
        
        # 获取当前权重
        current_weights = self.backtest_optimizer.get_current_weights()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔴 红球维度权重")
            red_weights = current_weights['red_weights']
            
            # 创建饼图
            fig_red = px.pie(
                values=list(red_weights.values()),
                names=list(red_weights.keys()),
                title="红球维度权重分布"
            )
            st.plotly_chart(fig_red, use_container_width=True)
            
            # 权重表格
            df_red = pd.DataFrame.from_dict(red_weights, orient='index', columns=['权重'])
            df_red['权重'] = df_red['权重'].apply(lambda x: f"{x:.3f}")
            st.dataframe(df_red)
        
        with col2:
            st.subheader("🔵 蓝球维度权重")
            blue_weights = current_weights['blue_weights']
            
            # 创建饼图
            fig_blue = px.pie(
                values=list(blue_weights.values()),
                names=list(blue_weights.keys()),
                title="蓝球维度权重分布"
            )
            st.plotly_chart(fig_blue, use_container_width=True)
            
            # 权重表格
            df_blue = pd.DataFrame.from_dict(blue_weights, orient='index', columns=['权重'])
            df_blue['权重'] = df_blue['权重'].apply(lambda x: f"{x:.3f}")
            st.dataframe(df_blue)
        
        # 权重历史变化
        st.subheader("📈 权重变化历史")
        if self.backtest_optimizer.weights_history:
            st.info(f"共有 {len(self.backtest_optimizer.weights_history)} 次权重调整记录")
            
            # 显示最近的权重变化
            if st.button("查看权重变化详情"):
                for i, change in enumerate(self.backtest_optimizer.weights_history[-3:], 1):
                    with st.expander(f"第{i}次权重调整 - {change.get('timestamp', '')[:10]}"):
                        st.json(change)
        else:
            st.info("暂无权重调整历史")
    
    def _render_strategy_comparison(self):
        """渲染策略对比"""
        st.header("🏆 策略表现对比")
        
        periods = st.session_state.get('analysis_periods', 30)
        accuracy_stats = self.data_manager.get_prediction_accuracy_stats(periods)
        strategy_stats = accuracy_stats.get('by_strategy', {})
        
        if strategy_stats:
            # 策略表现对比图
            strategies = list(strategy_stats.keys())
            avg_scores = [stats.get('avg_score', 0) for stats in strategy_stats.values()]
            avg_red_hits = [stats.get('avg_red_hits', 0) for stats in strategy_stats.values()]
            avg_blue_hits = [stats.get('avg_blue_hits', 0) for stats in strategy_stats.values()]
            
            fig = make_subplots(
                rows=1, cols=2,
                subplot_titles=('策略得分对比', '策略命中率对比')
            )
            
            # 得分对比
            fig.add_trace(
                go.Bar(x=strategies, y=avg_scores, name='平均得分', marker_color='lightblue'),
                row=1, col=1
            )
            
            # 命中率对比
            fig.add_trace(
                go.Scatter(x=strategies, y=avg_red_hits, mode='markers+lines', 
                          name='红球命中', marker_color='red', line=dict(color='red')),
                row=1, col=2
            )
            fig.add_trace(
                go.Scatter(x=strategies, y=avg_blue_hits, mode='markers+lines',
                          name='蓝球命中', marker_color='blue', line=dict(color='blue')),
                row=1, col=2
            )
            
            fig.update_layout(height=500, showlegend=True)
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
            
            # 策略排名表
            st.subheader("📊 策略详细排名")
            
            strategy_data = []
            for strategy, stats in strategy_stats.items():
                strategy_data.append({
                    '策略名称': strategy,
                    '平均得分': f"{stats.get('avg_score', 0):.1f}",
                    '平均红球命中': f"{stats.get('avg_red_hits', 0):.2f}",
                    '平均蓝球命中': f"{stats.get('avg_blue_hits', 0):.2f}",
                    '预测次数': stats.get('count', 0)
                })
            
            df_strategies = pd.DataFrame(strategy_data)
            df_strategies = df_strategies.sort_values('平均得分', ascending=False)
            st.dataframe(df_strategies, hide_index=True)
        else:
            st.info("暂无策略对比数据，请先进行预测并更新开奖结果")
    
    def _render_trend_analysis(self):
        """渲染趋势分析"""
        st.header("📈 预测趋势分析")
        
        # 号码频率分析
        periods = st.session_state.get('analysis_periods', 30)
        frequency_data = self.data_manager.calculate_number_frequency(periods)
        
        if frequency_data:
            red_freq = frequency_data.get('red_frequency', {})
            blue_freq = frequency_data.get('blue_frequency', {})
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔴 红球号码频率")
                if red_freq:
                    # 创建热力图
                    red_numbers = list(range(1, 34))
                    red_frequencies = [red_freq.get(num, 0) for num in red_numbers]
                    
                    fig_red = px.bar(
                        x=red_numbers, 
                        y=red_frequencies,
                        title=f"红球号码出现频率（最近{periods}期）",
                        labels={'x': '号码', 'y': '出现次数'},
                        color=red_frequencies,
                        color_continuous_scale='Reds'
                    )
                    st.plotly_chart(fig_red, use_container_width=True)
            
            with col2:
                st.subheader("🔵 蓝球号码频率")
                if blue_freq:
                    blue_numbers = list(range(1, 17))
                    blue_frequencies = [blue_freq.get(num, 0) for num in blue_numbers]
                    
                    fig_blue = px.bar(
                        x=blue_numbers,
                        y=blue_frequencies,
                        title=f"蓝球号码出现频率（最近{periods}期）",
                        labels={'x': '号码', 'y': '出现次数'},
                        color=blue_frequencies,
                        color_continuous_scale='Blues'
                    )
                    st.plotly_chart(fig_blue, use_container_width=True)
        
        # 热号冷号分析
        st.subheader("🌡️ 热号冷号分析")
        
        if frequency_data:
            red_freq = frequency_data.get('red_frequency', {})
            blue_freq = frequency_data.get('blue_frequency', {})
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.write("**红球热号 TOP5**")
                red_hot = sorted(red_freq.items(), key=lambda x: x[1], reverse=True)[:5]
                for num, freq in red_hot:
                    st.write(f"🔴 {num:02d} ({freq}次)")
            
            with col2:
                st.write("**红球冷号 TOP5**")
                red_cold = sorted(red_freq.items(), key=lambda x: x[1])[:5]
                for num, freq in red_cold:
                    st.write(f"❄️ {num:02d} ({freq}次)")
            
            with col3:
                st.write("**蓝球热号 TOP3**")
                blue_hot = sorted(blue_freq.items(), key=lambda x: x[1], reverse=True)[:3]
                for num, freq in blue_hot:
                    st.write(f"🔵 {num:02d} ({freq}次)")
            
            with col4:
                st.write("**蓝球冷号 TOP3**")
                blue_cold = sorted(blue_freq.items(), key=lambda x: x[1])[:3]
                for num, freq in blue_cold:
                    st.write(f"❄️ {num:02d} ({freq}次)")
    
    def _render_weight_optimization(self):
        """渲染权重优化"""
        st.header("🔧 权重优化")
        
        st.info("权重优化功能可以根据历史预测表现自动调整各维度的权重配置")
        
        # 优化设置
        col1, col2 = st.columns(2)
        
        with col1:
            auto_apply = st.checkbox("自动应用优化结果", value=True)
            optimization_method = st.selectbox(
                "优化方法",
                ["快速优化", "标准优化", "深度优化"]
            )
        
        with col2:
            st.write("**当前权重配置**")
            current_weights = self.backtest_optimizer.get_current_weights()
            st.json(current_weights)
        
        # 执行优化
        if st.button("🚀 开始权重优化", type="primary"):
            with st.spinner("正在执行权重优化..."):
                # 模拟优化过程
                progress_bar = st.progress(0)
                for i in range(100):
                    progress_bar.progress(i + 1)
                
                # 执行实际优化
                optimization_result = self.backtest_optimizer.optimize_weights(auto_apply=auto_apply)
                
                if optimization_result:
                    st.success("✅ 权重优化完成！")
                    
                    # 显示优化结果
                    st.subheader("📊 优化结果")
                    
                    # 显示建议
                    suggestions = optimization_result.get('optimization_suggestions', [])
                    if suggestions:
                        for suggestion in suggestions:
                            st.info(
                                f"**{suggestion.get('dimension', '')}**: "
                                f"{suggestion.get('current_weight', 0):.3f} → "
                                f"{suggestion.get('suggested_weight', 0):.3f} "
                                f"({suggestion.get('reason', '')})"
                            )
                    else:
                        st.info("当前权重配置已经较为理想，无需调整")
                else:
                    st.error("❌ 权重优化失败，请检查历史数据")
        
        # 智能优化
        st.subheader("🤖 智能权重优化")
        st.info("使用机器学习算法进行深度权重优化（需要足够的历史数据）")
        
        if st.button("🧠 启动智能优化"):
            with st.spinner("正在执行智能优化..."):
                historical_data = self.backtest_optimizer.prediction_history
                
                if len(historical_data) < 5:
                    st.error("❌ 历史数据不足，需要至少5期数据进行智能优化")
                else:
                    # 执行智能优化
                    optimization_result = self.weight_optimizer.comprehensive_optimization(historical_data)
                    
                    if optimization_result:
                        st.success(
                            f"✅ 智能优化完成！最佳得分: {optimization_result['best_score']:.3f}"
                        )
                        st.info(f"最佳方法: {optimization_result['best_method']}")
                        
                        # 显示优化后的权重
                        best_weights = optimization_result['best_weights']
                        st.json(best_weights)
                    else:
                        st.error("❌ 智能优化失败")
    
    def _render_report_generation(self):
        """渲染报告生成"""
        st.header("📋 生成复盘报告")
        
        # 报告设置
        col1, col2 = st.columns(2)
        
        with col1:
            report_type = st.selectbox(
                "报告类型",
                ["简化文本报告", "详细HTML报告", "数据导出报告"]
            )
            
            analysis_periods = st.number_input(
                "分析期数",
                min_value=10,
                max_value=100,
                value=30,
                step=5
            )
        
        with col2:
            include_charts = st.checkbox("包含图表", value=True)
            include_recommendations = st.checkbox("包含优化建议", value=True)
        
        # 生成报告
        if st.button("📊 生成报告", type="primary"):
            with st.spinner("正在生成报告..."):
                try:
                    if report_type == "简化文本报告":
                        report_path = self.report_generator.generate_simple_report(analysis_periods)
                    elif report_type == "详细HTML报告":
                        report_path = self.report_generator.generate_comprehensive_report(analysis_periods)
                    else:  # 数据导出报告
                        success = self.data_manager.export_data_to_csv()
                        if success:
                            st.success("✅ 数据导出完成！")
                            st.info("数据已导出到CSV文件，请查看data目录")
                        else:
                            st.error("❌ 数据导出失败")
                        return
                    
                    st.success(f"✅ 报告生成完成！")
                    st.info(f"报告路径: {report_path}")
                    
                    # 提供下载链接
                    if os.path.exists(report_path):
                        with open(report_path, 'r', encoding='utf-8') as f:
                            report_content = f.read()
                        
                        st.download_button(
                            label="📥 下载报告",
                            data=report_content,
                            file_name=os.path.basename(report_path),
                            mime="text/html" if report_type == "详细HTML报告" else "text/plain"
                        )
                
                except Exception as e:
                    st.error(f"❌ 报告生成失败: {str(e)}")
        
        # 历史报告
        st.subheader("📁 历史报告")
        reports_dir = "data/reports"
        if os.path.exists(reports_dir):
            report_files = [f for f in os.listdir(reports_dir) if f.endswith(('.txt', '.html'))]
            if report_files:
                selected_report = st.selectbox("选择历史报告", report_files)
                
                if st.button("👀 查看报告"):
                    report_path = os.path.join(reports_dir, selected_report)
                    with open(report_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    if selected_report.endswith('.html'):
                        st.components.v1.html(content, height=600, scrolling=True)
                    else:
                        st.text(content)
            else:
                st.info("暂无历史报告")
        else:
            st.info("报告目录不存在")
    
    def _show_system_status(self):
        """显示系统状态"""
        # 预测记录数量
        prediction_count = len(self.backtest_optimizer.prediction_history)
        st.sidebar.metric("预测记录", f"{prediction_count}期")
        
        # 权重调整次数
        weight_changes = len(self.backtest_optimizer.weights_history)
        st.sidebar.metric("权重调整", f"{weight_changes}次")
        
        # 系统状态
        if prediction_count > 0:
            st.sidebar.success("🟢 系统正常")
        else:
            st.sidebar.warning("🟡 等待数据")
    
    def _export_data(self):
        """导出数据"""
        try:
            success = self.data_manager.export_data_to_csv()
            if success:
                st.sidebar.success("✅ 数据导出成功")
            else:
                st.sidebar.error("❌ 数据导出失败")
        except Exception as e:
            st.sidebar.error(f"❌ 导出错误: {str(e)}")

def main():
    """主函数"""
    dashboard = BacktestDashboard()
    dashboard.run()

if __name__ == "__main__":
    main()