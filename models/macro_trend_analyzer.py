#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
宏观趋势分析模块
"""

from typing import List, Dict, Tuple
from collections import Counter


class MacroTrendAnalyzer:
    """宏观趋势分析器"""
    
    def __init__(self, cold_threshold: float = 2.5, hot_threshold: float = 1.0):
        """
        初始化分析器
        
        Args:
            cold_threshold: 冷号阈值
            hot_threshold: 热号阈值
        """
        self.cold_threshold = cold_threshold
        self.hot_threshold = hot_threshold
    
    def analyze_cold_warm_hot_distribution(self, historical_data: List[Dict], 
                                         desire_indicators: Dict) -> Dict:
        """
        分析冷温热号码分布
        
        Args:
            historical_data: 历史开奖数据
            desire_indicators: 欲出几率指标
            
        Returns:
            Dict: 分布分析结果
        """
        # 分类号码
        cold_pool = [ball for ball, desire in desire_indicators['red_desire'].items() 
                    if desire > self.cold_threshold]
        warm_pool = [ball for ball, desire in desire_indicators['red_desire'].items() 
                    if self.hot_threshold <= desire <= self.cold_threshold]
        hot_pool = [ball for ball, desire in desire_indicators['red_desire'].items() 
                   if desire < self.hot_threshold]
        
        return {
            'cold_pool': cold_pool,
            'warm_pool': warm_pool,
            'hot_pool': hot_pool
        }
    
    def diagnose_macro_trend(self, historical_data: List[Dict], 
                           recent_periods: int = 10) -> Tuple[str, Dict]:
        """
        诊断宏观趋势
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            Tuple[str, Dict]: 趋势判断和详细数据
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
            
        recent_data = historical_data[-recent_periods:]
        
        # 获取最新的冷温热分区
        analyzer = MacroTrendAnalyzer()
        indicators = self._calculate_simple_indicators(historical_data)
        pools = analyzer.analyze_cold_warm_hot_distribution(historical_data, indicators)
        
        # 统计近期冷温热号码分布
        distribution = {'cold': 0, 'warm': 0, 'hot': 0}
        
        for record in recent_data:
            for red_ball in record['red']:
                if red_ball in pools['cold_pool']:
                    distribution['cold'] += 1
                elif red_ball in pools['warm_pool']:
                    distribution['warm'] += 1
                elif red_ball in pools['hot_pool']:
                    distribution['hot'] += 1
        
        total_balls = recent_periods * 6
        
        ratios = {
            'cold': distribution['cold'] / total_balls,
            'warm': distribution['warm'] / total_balls,
            'hot': distribution['hot'] / total_balls
        }
        
        # 判断宏观趋势
        if ratios['hot'] > 0.5:
            trend = "热码强延续期"
        elif ratios['cold'] > 0.4:
            trend = "冷码回补期"
        elif abs(ratios['hot'] - ratios['warm']) < 0.1 and abs(ratios['warm'] - ratios['cold']) < 0.1:
            trend = "均衡震荡期"
        else:
            if ratios['hot'] > ratios['warm'] and ratios['hot'] > ratios['cold']:
                trend = "偏热震荡期"
            elif ratios['cold'] > ratios['hot'] and ratios['cold'] > ratios['warm']:
                trend = "偏冷震荡期"
            else:
                trend = "温码主导期"
        
        return trend, {
            'distribution': distribution,
            'ratios': ratios,
            'pools': pools
        }
    
    def _calculate_simple_indicators(self, historical_data: List[Dict]) -> Dict:
        """
        简化计算指标（用于演示）
        
        Args:
            historical_data: 历史开奖数据
            
        Returns:
            Dict: 简化指标
        """
        # 统计红球出现频率
        red_frequency = Counter()
        blue_frequency = Counter()
        
        for record in historical_data:
            red_frequency.update(record['red'])
            blue_frequency[record['blue']] += 1
        
        # 简化计算欲出几率
        red_desire = {}
        blue_desire = {}
        
        total_issues = len(historical_data)
        expected_red_freq = total_issues * 6 / 33  # 红球理论出现次数
        expected_blue_freq = total_issues / 16     # 蓝球理论出现次数
        
        for ball in range(1, 34):
            actual_freq = red_frequency.get(ball, 0)
            red_desire[ball] = actual_freq / expected_red_freq if expected_red_freq > 0 else 0
            
        for ball in range(1, 17):
            actual_freq = blue_frequency.get(ball, 0)
            blue_desire[ball] = actual_freq / expected_blue_freq if expected_blue_freq > 0 else 0
        
        return {
            'red_frequency': dict(red_frequency),
            'blue_frequency': dict(blue_frequency),
            'red_desire': red_desire,
            'blue_desire': blue_desire
        }
    
    def analyze_trend_strength(self, historical_data: List[Dict], 
                             trend_type: str, recent_periods: int = 5) -> Dict[str, float]:
        """
        分析趋势强度
        
        Args:
            historical_data: 历史开奖数据
            trend_type: 趋势类型
            recent_periods: 分析最近几期数据
            
        Returns:
            Dict[str, float]: 趋势强度分析
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
            
        recent_data = historical_data[-recent_periods:]
        
        strength_indicators: Dict[str, float] = {
            'continuity': 0.0,  # 连续性
            'intensity': 0.0,   # 强度
            'stability': 0.0    # 稳定性
        }
        
        # 计算连续性（趋势持续的期数）
        continuous_periods = 0
        for i in range(len(historical_data) - 1, max(0, len(historical_data) - 10), -1):
            # 简化判断逻辑
            continuous_periods += 1
        
        strength_indicators['continuity'] = min(continuous_periods / 10, 1.0)
        
        # 计算强度（趋势的明显程度）
        if trend_type == "热码强延续期":
            strength_indicators['intensity'] = 0.8
        elif trend_type == "冷码回补期":
            strength_indicators['intensity'] = 0.7
        else:
            strength_indicators['intensity'] = 0.5
        
        # 计算稳定性（趋势波动程度）
        strength_indicators['stability'] = 0.6
        
        return strength_indicators


def main():
    """主函数 - 宏观趋势分析示例"""
    print("宏观趋势分析示例")
    
    # 创建示例数据
    sample_data = []
    for i in range(50):
        sample_data.append({
            'issue': 2025001 + i,
            'date': f'2025-01-{i+1:02d}',
            'red': [1, 5, 12, 18, 25, 30],
            'blue': 8
        })
    
    # 创建分析器
    analyzer = MacroTrendAnalyzer()
    
    # 诊断宏观趋势
    trend, details = analyzer.diagnose_macro_trend(sample_data)
    
    print(f"宏观趋势: {trend}")
    print(f"分布: {details['distribution']}")
    print(f"比例: {details['ratios']}")


if __name__ == "__main__":
    main()