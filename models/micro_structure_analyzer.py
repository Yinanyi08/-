#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
微观结构分析模块
"""

from typing import List, Dict, Tuple
from collections import Counter


class MicroStructureAnalyzer:
    """微观结构分析器"""
    
    def analyze_consecutive_numbers(self, historical_data: List[Dict], 
                                 recent_periods: int = 15) -> Dict:
        """
        分析连号情况（二连号、三连号、斜连号）
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            Dict: 连号分析结果
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
            
        recent_data = historical_data[-recent_periods:]
        
        # 统计各类连号
        consecutive_stats = {
            'two_consecutive': 0,    # 二连号
            'three_consecutive': 0,  # 三连号
            'diagonal_consecutive': 0 # 斜连号
        }
        
        for record in recent_data:
            red_balls = sorted(record['red'])
            
            # 分析二连号
            for i in range(len(red_balls) - 1):
                if red_balls[i+1] - red_balls[i] == 1:
                    consecutive_stats['two_consecutive'] += 1
            
            # 分析三连号
            for i in range(len(red_balls) - 2):
                if (red_balls[i+1] - red_balls[i] == 1 and 
                    red_balls[i+2] - red_balls[i+1] == 1):
                    consecutive_stats['three_consecutive'] += 1
        
        # 计算平均值
        avg_two = consecutive_stats['two_consecutive'] / recent_periods
        avg_three = consecutive_stats['three_consecutive'] / recent_periods
        
        # 判断活跃度
        if avg_two > 1.5:
            two_activity = "强"
        elif avg_two > 0.8:
            two_activity = "中"
        else:
            two_activity = "弱"
            
        if avg_three > 0.5:
            three_activity = "强"
        elif avg_three > 0.2:
            three_activity = "中"
        else:
            three_activity = "弱"
        
        return {
            'stats': consecutive_stats,
            'averages': {
                'two_avg': avg_two,
                'three_avg': avg_three
            },
            'activity': {
                'two': two_activity,
                'three': three_activity
            }
        }
    
    def analyze_repeat_numbers(self, historical_data: List[Dict], 
                             recent_periods: int = 15) -> Dict:
        """
        分析重号情况
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            Dict: 重号分析结果
        """
        if len(historical_data) < recent_periods or recent_periods < 2:
            return {
                'repeat_count': 0,
                'avg_repeat': 0,
                'probability': "低"
            }
        
        recent_data = historical_data[-recent_periods:]
        
        # 统计重号
        repeat_count = 0
        for i in range(1, len(recent_data)):
            current_red = set(recent_data[i]['red'])
            previous_red = set(recent_data[i-1]['red'])
            repeat_count += len(current_red.intersection(previous_red))
        
        avg_repeat = repeat_count / (recent_periods - 1)
        
        # 判断重号概率
        if avg_repeat > 1.2:
            probability = "高"
        elif avg_repeat > 0.8:
            probability = "中"
        else:
            probability = "低"
        
        return {
            'repeat_count': repeat_count,
            'avg_repeat': avg_repeat,
            'probability': probability
        }
    
    def analyze_same_tail_numbers(self, historical_data: List[Dict], 
                                recent_periods: int = 15) -> Dict:
        """
        分析同尾号情况（热尾追踪与冷尾回补）
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            Dict: 同尾号分析结果
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
            
        recent_data = historical_data[-recent_periods:]
        
        # 统计尾数出现频率
        tail_counter = Counter()
        for record in recent_data:
            tails = [ball % 10 for ball in record['red']]
            tail_counter.update(tails)
        
        # 找出最热和最冷的尾数
        if tail_counter:
            hottest_tails = tail_counter.most_common(3)  # 最热的3个尾数
            coldest_tails = tail_counter.most_common()[:-4:-1]  # 最冷的3个尾数
            
            # 判断趋势
            hot_tail_trend = f"{hottest_tails[0][0]}尾数同尾号趋势强劲" if hottest_tails else ""
            cold_tail_trend = f"需警惕{coldest_tails[0][0]}尾数的回补" if coldest_tails else ""
        else:
            hottest_tails = []
            coldest_tails = []
            hot_tail_trend = ""
            cold_tail_trend = ""
        
        return {
            'tail_counter': dict(tail_counter),
            'hottest_tails': hottest_tails,
            'coldest_tails': coldest_tails,
            'hot_tail_trend': hot_tail_trend,
            'cold_tail_trend': cold_tail_trend
        }
    
    def diagnose_micro_trend(self, historical_data: List[Dict], 
                           recent_periods: int = 15) -> str:
        """
        微观趋势诊断
        
        Args:
            historical_data: 历史开奖数据
            recent_periods: 分析最近几期数据
            
        Returns:
            str: 微观趋势判断
        """
        if len(historical_data) < recent_periods:
            recent_periods = len(historical_data)
            
        recent_data = historical_data[-recent_periods:]
        
        # 分析各类微观特征
        consecutive_analysis = self.analyze_consecutive_numbers(historical_data, recent_periods)
        repeat_analysis = self.analyze_repeat_numbers(historical_data, recent_periods)
        tail_analysis = self.analyze_same_tail_numbers(historical_data, recent_periods)
        
        diagnosis = []
        
        # 连号诊断
        if consecutive_analysis['activity']['two'] == "强":
            diagnosis.append("近期二连号表现极度活跃")
        elif consecutive_analysis['activity']['two'] == "中":
            diagnosis.append("近期二连号表现中等活跃")
            
        if consecutive_analysis['activity']['three'] == "强":
            diagnosis.append("近期三连号表现极度活跃")
        
        # 重号诊断
        if repeat_analysis['probability'] == "高":
            diagnosis.append("重号概率走高")
        elif repeat_analysis['probability'] == "中":
            diagnosis.append("重号概率适中")
        
        # 同尾号诊断
        if tail_analysis['hot_tail_trend']:
            diagnosis.append(tail_analysis['hot_tail_trend'])
        if tail_analysis['cold_tail_trend']:
            diagnosis.append(tail_analysis['cold_tail_trend'])
        
        if not diagnosis:
            diagnosis.append("号码分布相对均衡")
        
        return "；".join(diagnosis)


def main():
    """主函数 - 微观结构分析示例"""
    print("微观结构分析示例")
    
    # 创建示例数据
    sample_data = []
    for i in range(50):
        sample_data.append({
            'issue': 2025001 + i,
            'date': f'2025-01-{i+1:02d}',
            'red': [1, 2, 12, 18, 25, 30],  # 包含连号
            'blue': 8
        })
    
    # 创建分析器
    analyzer = MicroStructureAnalyzer()
    
    # 分析连号
    consecutive_result = analyzer.analyze_consecutive_numbers(sample_data)
    print(f"连号分析: {consecutive_result}")
    
    # 分析重号
    repeat_result = analyzer.analyze_repeat_numbers(sample_data)
    print(f"重号分析: {repeat_result}")
    
    # 分析同尾号
    tail_result = analyzer.analyze_same_tail_numbers(sample_data)
    print(f"同尾号分析: {tail_result}")
    
    # 微观趋势诊断
    micro_trend = analyzer.diagnose_micro_trend(sample_data)
    print(f"微观趋势: {micro_trend}")


if __name__ == "__main__":
    main()