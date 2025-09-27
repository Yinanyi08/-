#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
数据可视化工具模块
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict
from collections import Counter


class LotteryVisualizer:
    """彩票数据可视化器"""
    
    def __init__(self):
        """初始化可视化器"""
        # 设置中文字体支持
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
        plt.rcParams['axes.unicode_minus'] = False
    
    def plot_number_frequency(self, historical_data: List[Dict], 
                            ball_type: str = 'red') -> plt.Figure:
        """
        绘制号码频率分布图
        
        Args:
            historical_data: 历史开奖数据
            ball_type: 球类型 ('red' 或 'blue')
            
        Returns:
            plt.Figure: 图形对象
        """
        # 统计号码出现频率
        frequency_counter = Counter()
        
        if ball_type == 'red':
            ball_range = range(1, 34)
            for record in historical_data:
                frequency_counter.update(record['red'])
        else:
            ball_range = range(1, 17)
            for record in historical_data:
                frequency_counter[record['blue']] += 1
        
        # 准备数据
        numbers = list(ball_range)
        frequencies = [frequency_counter[i] for i in ball_range]
        
        # 创建图形
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # 绘制柱状图
        bars = ax.bar(numbers, frequencies, color='skyblue', edgecolor='navy', alpha=0.7)
        
        # 设置标题和标签
        ax.set_title(f'{ball_type.capitalize()} Ball Frequency Distribution', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Ball Number', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        
        # 添加数值标签
        for bar, freq in zip(bars, frequencies):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                   str(freq), ha='center', va='bottom', fontsize=8)
        
        # 设置网格
        ax.grid(axis='y', alpha=0.3)
        
        # 设置x轴刻度
        ax.set_xticks(numbers)
        ax.set_xticklabels([str(n) for n in numbers], rotation=0)
        
        plt.tight_layout()
        return fig
    
    def plot_cold_warm_hot_distribution(self, pools: Dict) -> plt.Figure:
        """
        绘制冷温热号码分布图
        
        Args:
            pools: 号码池字典
            
        Returns:
            plt.Figure: 图形对象
        """
        # 准备数据
        categories = ['Cold', 'Warm', 'Hot']
        red_counts = [len(pools['cold_pool']['red']), 
                     len(pools['warm_pool']['red']), 
                     len(pools['hot_pool']['red'])]
        blue_counts = [len(pools['cold_pool']['blue']), 
                      len(pools['warm_pool']['blue']), 
                      len(pools['hot_pool']['blue'])]
        
        # 设置柱状图位置
        x = np.arange(len(categories))
        width = 0.35
        
        # 创建图形
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # 绘制柱状图
        rects1 = ax.bar(x - width/2, red_counts, width, label='Red Balls', 
                       color='lightcoral', alpha=0.8)
        rects2 = ax.bar(x + width/2, blue_counts, width, label='Blue Balls', 
                       color='lightblue', alpha=0.8)
        
        # 设置标题和标签
        ax.set_title('Cold-Warm-Hot Number Distribution', fontsize=16, fontweight='bold')
        ax.set_xlabel('Temperature Category', fontsize=12)
        ax.set_ylabel('Number Count', fontsize=12)
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend()
        
        # 添加数值标签
        def add_value_labels(rects):
            for rect in rects:
                height = rect.get_height()
                ax.annotate('{}'.format(int(height)),
                           xy=(rect.get_x() + rect.get_width() / 2, height),
                           xytext=(0, 3),  # 3 points vertical offset
                           textcoords="offset points",
                           ha='center', va='bottom')
        
        add_value_labels(rects1)
        add_value_labels(rects2)
        
        # 设置网格
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_trend_analysis(self, historical_data: List[Dict], 
                          recent_periods: int = 20) -> plt.Figure:
        """
        绘制趋势分析图
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            plt.Figure: 图形对象
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
        
        recent_data = historical_data[-recent_periods:]
        
        # 准备数据
        issues = [record['issue'] for record in recent_data]
        red_sums = [sum(record['red']) for record in recent_data]
        red_max = [max(record['red']) for record in recent_data]
        red_min = [min(record['red']) for record in recent_data]
        
        # 创建图形
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # 绘制多条线
        ax.plot(issues, red_sums, marker='o', linewidth=2, label='Red Ball Sum', 
               color='green', markersize=4)
        ax.plot(issues, red_max, marker='s', linewidth=1.5, label='Max Red Ball', 
               color='red', markersize=3, alpha=0.7)
        ax.plot(issues, red_min, marker='^', linewidth=1.5, label='Min Red Ball', 
               color='blue', markersize=3, alpha=0.7)
        
        # 设置标题和标签
        ax.set_title('Lottery Trend Analysis (Recent Issues)', 
                    fontsize=16, fontweight='bold')
        ax.set_xlabel('Issue Number', fontsize=12)
        ax.set_ylabel('Ball Number', fontsize=12)
        ax.legend()
        
        # 设置x轴刻度
        if len(issues) > 10:
            step = len(issues) // 10
            ax.set_xticks(issues[::step])
        else:
            ax.set_xticks(issues)
        
        # 设置网格
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_consecutive_analysis(self, consecutive_stats: Dict) -> plt.Figure:
        """
        绘制连号分析图
        
        Args:
            consecutive_stats: 连号统计数据
            
        Returns:
            plt.Figure: 图形对象
        """
        # 准备数据
        categories = ['Two Consecutive', 'Three Consecutive']
        values = [consecutive_stats['two_consecutive'], 
                 consecutive_stats['three_consecutive']]
        
        # 创建图形
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # 绘制柱状图
        bars = ax.bar(categories, values, color=['orange', 'purple'], alpha=0.7)
        
        # 设置标题和标签
        ax.set_title('Consecutive Number Analysis', fontsize=16, fontweight='bold')
        ax.set_ylabel('Count', fontsize=12)
        
        # 添加数值标签
        for bar, value in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                   str(value), ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        # 设置网格
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def save_plot(self, fig: plt.Figure, filename: str, dpi: int = 300):
        """
        保存图形到文件
        
        Args:
            fig: 图形对象
            filename: 文件名
            dpi: 分辨率
        """
        try:
            fig.savefig(filename, dpi=dpi, bbox_inches='tight')
            print(f"图形已保存到: {filename}")
        except Exception as e:
            print(f"保存图形失败: {e}")
    
    def show_plot(self, fig: plt.Figure):
        """
        显示图形
        
        Args:
            fig: 图形对象
        """
        try:
            plt.show()
        except Exception as e:
            print(f"显示图形失败: {e}")


def main():
    """主函数 - 可视化示例"""
    print("彩票数据可视化示例")
    
    # 创建示例数据
    sample_data = []
    for i in range(50):
        sample_data.append({
            'issue': 2025001 + i,
            'date': f'2025-01-{i+1:02d}',
            'red': [1, 5, 12, 18, 25, 30],
            'blue': 8
        })
    
    # 创建可视化器
    visualizer = LotteryVisualizer()
    
    # 创建示例号码池
    sample_pools = {
        'cold_pool': {
            'red': [1, 5, 9, 13, 17, 21, 25, 29, 33],
            'blue': [1, 5, 9, 13, 16]
        },
        'warm_pool': {
            'red': [2, 6, 10, 14, 18, 22, 26, 30],
            'blue': [2, 6, 10, 14]
        },
        'hot_pool': {
            'red': [3, 4, 7, 8, 11, 12, 15, 16, 19, 20, 23, 24, 27, 28, 31, 32],
            'blue': [3, 4, 7, 8, 11, 12, 15]
        }
    }
    
    # 示例：绘制红球频率分布图
    print("创建红球频率分布图...")
    fig1 = visualizer.plot_number_frequency(sample_data, 'red')
    visualizer.save_plot(fig1, '../data/visualizations/red_frequency.png')
    
    # 示例：绘制冷温热分布图
    print("创建冷温热分布图...")
    fig2 = visualizer.plot_cold_warm_hot_distribution(sample_pools)
    visualizer.save_plot(fig2, '../data/visualizations/cold_warm_hot.png')
    
    # 示例：绘制趋势分析图
    print("创建趋势分析图...")
    fig3 = visualizer.plot_trend_analysis(sample_data)
    visualizer.save_plot(fig3, '../data/visualizations/trend_analysis.png')
    
    print("可视化示例完成！图形已保存到 data/visualizations/ 目录。")


if __name__ == "__main__":
    main()