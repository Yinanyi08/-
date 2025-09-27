# -*- coding: utf-8 -*-
"""
双色球预测系统复盘优化器
通过不断复盘优化各个维度的权重，提高预测准确率
"""

import json
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import os
from collections import defaultdict
import matplotlib.pyplot as plt
import seaborn as sns

class BacktestOptimizer:
    """复盘优化器 - 通过分析历史预测结果优化权重"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.backtest_dir = os.path.join(data_dir, "backtest")
        self.results_file = os.path.join(self.backtest_dir, "prediction_results.json")
        self.weights_history_file = os.path.join(self.backtest_dir, "weights_history.json")
        self.optimization_log_file = os.path.join(self.backtest_dir, "optimization_log.json")
        
        # 确保目录存在
        os.makedirs(self.backtest_dir, exist_ok=True)
        
        # 当前权重配置（六维度）
        self.current_weights = {
            'red_weights': {
                'miss_data': 0.25,      # 遗漏数据权重
                'wuxing': 0.20,         # 五行分析权重
                'big_small': 0.20,      # 大小走势权重
                'odd_even': 0.20,       # 奇偶走势权重
                'deep_learning': 0.15   # 深度学习权重
            },
            'blue_weights': {
                'miss_data': 0.50,      # 遗漏数据权重
                'distribution': 0.30,   # 分布分析权重
                'deep_learning': 0.20   # 深度学习权重
            }
        }
        
        # 历史预测结果
        self.prediction_history = []
        self.weights_history = []
        self.optimization_metrics = []
        
        # 加载历史数据
        self._load_history()
    
    def _load_history(self):
        """加载历史记录"""
        try:
            # 加载预测结果历史
            if os.path.exists(self.results_file):
                with open(self.results_file, 'r', encoding='utf-8') as f:
                    self.prediction_history = json.load(f)
            
            # 加载权重历史
            if os.path.exists(self.weights_history_file):
                with open(self.weights_history_file, 'r', encoding='utf-8') as f:
                    self.weights_history = json.load(f)
            
            # 加载优化日志
            if os.path.exists(self.optimization_log_file):
                with open(self.optimization_log_file, 'r', encoding='utf-8') as f:
                    self.optimization_metrics = json.load(f)
        except Exception as e:
            print(f"加载历史数据时出错: {e}")
    
    def record_prediction_result(self, prediction_data: Dict, actual_result: Dict = None):
        """记录预测结果"""
        timestamp = datetime.now().isoformat()
        
        result_record = {
            'timestamp': timestamp,
            'issue_number': prediction_data.get('issue_number'),
            'predicted_combinations': prediction_data.get('combinations', []),
            'weights_used': self.current_weights.copy(),
            'actual_result': actual_result,
            'accuracy_scores': None  # 将在实际开奖后计算
        }
        
        self.prediction_history.append(result_record)
        
        # 保存到文件
        with open(self.results_file, 'w', encoding='utf-8') as f:
            json.dump(self.prediction_history, f, ensure_ascii=False, indent=2)
        
        print(f"✓ 已记录预测结果: {prediction_data.get('issue_number', 'Unknown')}")
    
    def update_actual_result(self, issue_number: str, actual_red_balls: List[int], actual_blue_ball: int):
        """更新实际开奖结果并计算准确率"""
        updated = False
        
        for record in self.prediction_history:
            if record['issue_number'] == issue_number:
                # 更新实际结果
                record['actual_result'] = {
                    'red_balls': sorted(actual_red_balls),
                    'blue_ball': actual_blue_ball,
                    'date': datetime.now().isoformat()
                }
                
                # 计算准确率分数
                accuracy_scores = self._calculate_accuracy_scores(
                    record['predicted_combinations'],
                    actual_red_balls,
                    actual_blue_ball
                )
                record['accuracy_scores'] = accuracy_scores
                
                updated = True
                break
        
        if updated:
            # 保存更新的结果
            with open(self.results_file, 'w', encoding='utf-8') as f:
                json.dump(self.prediction_history, f, ensure_ascii=False, indent=2)
            
            print(f"✓ 已更新开奖结果: {issue_number}")
            return True
        else:
            print(f"❌ 未找到对应的预测记录: {issue_number}")
            return False
    
    def _calculate_accuracy_scores(self, predicted_combinations: List[Dict], 
                                 actual_red: List[int], actual_blue: int) -> Dict:
        """计算预测准确率分数"""
        scores = {
            'best_red_match': 0,
            'best_blue_match': 0,
            'best_total_score': 0,
            'combination_scores': [],
            'red_hit_distribution': defaultdict(int),
            'blue_hit_rate': 0
        }
        
        actual_red_set = set(actual_red)
        blue_hits = 0
        
        # 分析每组预测的准确率
        for i, combo in enumerate(predicted_combinations):
            if 'red_balls' in combo and 'blue_ball' in combo:
                predicted_red_set = set(combo['red_balls'])
                predicted_blue = combo['blue_ball']
                
                # 计算红球命中数
                red_hits = len(predicted_red_set.intersection(actual_red_set))
                blue_hit = 1 if predicted_blue == actual_blue else 0
                
                # 计算总分（红球每命中1个得10分，蓝球命中得20分）
                total_score = red_hits * 10 + blue_hit * 20
                
                combo_score = {
                    'combination_index': i,
                    'strategy': combo.get('strategy', f'组合{i+1}'),
                    'red_hits': red_hits,
                    'blue_hit': blue_hit,
                    'total_score': total_score,
                    'predicted_red': combo['red_balls'],
                    'predicted_blue': combo['blue_ball']
                }
                scores['combination_scores'].append(combo_score)
                
                # 更新最佳匹配
                if red_hits > scores['best_red_match']:
                    scores['best_red_match'] = red_hits
                if blue_hit > scores['best_blue_match']:
                    scores['best_blue_match'] = blue_hit
                if total_score > scores['best_total_score']:
                    scores['best_total_score'] = total_score
                
                # 统计分布
                scores['red_hit_distribution'][red_hits] += 1
                blue_hits += blue_hit
        
        # 计算蓝球命中率
        scores['blue_hit_rate'] = blue_hits / len(predicted_combinations) if predicted_combinations else 0
        
        return scores
    
    def analyze_dimension_performance(self, recent_periods: int = 20) -> Dict:
        """分析各维度的表现"""
        if len(self.prediction_history) < 2:
            return {}
        
        # 获取最近N期有实际结果的记录
        recent_results = []
        for record in reversed(self.prediction_history):
            if record.get('actual_result') and record.get('accuracy_scores'):
                recent_results.append(record)
                if len(recent_results) >= recent_periods:
                    break
        
        if not recent_results:
            return {}
        
        analysis = {
            'overall_performance': {},
            'dimension_correlation': {},
            'weight_effectiveness': {},
            'optimization_suggestions': []
        }
        
        # 分析整体表现
        total_red_hits = 0
        total_blue_hits = 0
        total_combinations = 0
        best_scores = []
        
        for record in recent_results:
            scores = record['accuracy_scores']
            total_red_hits += scores['best_red_match']
            total_blue_hits += scores['best_blue_match']
            total_combinations += len(scores['combination_scores'])
            best_scores.append(scores['best_total_score'])
        
        analysis['overall_performance'] = {
            'avg_red_hits': total_red_hits / len(recent_results),
            'avg_blue_hits': total_blue_hits / len(recent_results),
            'avg_best_score': np.mean(best_scores),
            'score_std': np.std(best_scores),
            'periods_analyzed': len(recent_results)
        }
        
        # 分析权重与表现的相关性
        weights_vs_performance = []
        for record in recent_results:
            weights = record['weights_used']
            performance = record['accuracy_scores']['best_total_score']
            weights_vs_performance.append({
                'weights': weights,
                'performance': performance
            })
        
        # 计算各维度权重的有效性
        red_weight_correlations = {}
        blue_weight_correlations = {}
        
        for dimension in ['miss_data', 'wuxing', 'big_small', 'odd_even', 'deep_learning']:
            dimension_weights = [w['weights']['red_weights'].get(dimension, 0) for w in weights_vs_performance]
            performances = [w['performance'] for w in weights_vs_performance]
            
            if len(dimension_weights) > 1:
                correlation = np.corrcoef(dimension_weights, performances)[0, 1]
                red_weight_correlations[dimension] = correlation if not np.isnan(correlation) else 0
        
        for dimension in ['miss_data', 'distribution', 'deep_learning']:
            dimension_weights = [w['weights']['blue_weights'].get(dimension, 0) for w in weights_vs_performance]
            performances = [w['performance'] for w in weights_vs_performance]
            
            if len(dimension_weights) > 1:
                correlation = np.corrcoef(dimension_weights, performances)[0, 1]
                blue_weight_correlations[dimension] = correlation if not np.isnan(correlation) else 0
        
        analysis['dimension_correlation'] = {
            'red_dimensions': red_weight_correlations,
            'blue_dimensions': blue_weight_correlations
        }
        
        # 生成优化建议
        suggestions = []
        
        # 红球维度优化建议
        for dim, corr in red_weight_correlations.items():
            current_weight = self.current_weights['red_weights'][dim]
            if corr > 0.3:  # 正相关性较强
                if current_weight < 0.3:
                    suggestions.append({
                        'type': 'increase_weight',
                        'dimension': f'red_{dim}',
                        'current_weight': current_weight,
                        'suggested_weight': min(0.4, current_weight + 0.05),
                        'reason': f'{dim}维度与预测效果正相关性强(r={corr:.3f})'
                    })
            elif corr < -0.3:  # 负相关性较强
                if current_weight > 0.1:
                    suggestions.append({
                        'type': 'decrease_weight',
                        'dimension': f'red_{dim}',
                        'current_weight': current_weight,
                        'suggested_weight': max(0.05, current_weight - 0.05),
                        'reason': f'{dim}维度与预测效果负相关性强(r={corr:.3f})'
                    })
        
        # 蓝球维度优化建议
        for dim, corr in blue_weight_correlations.items():
            current_weight = self.current_weights['blue_weights'][dim]
            if corr > 0.3:  # 正相关性较强
                if current_weight < 0.5:
                    suggestions.append({
                        'type': 'increase_weight',
                        'dimension': f'blue_{dim}',
                        'current_weight': current_weight,
                        'suggested_weight': min(0.6, current_weight + 0.05),
                        'reason': f'{dim}维度与预测效果正相关性强(r={corr:.3f})'
                    })
            elif corr < -0.3:  # 负相关性较强
                if current_weight > 0.1:
                    suggestions.append({
                        'type': 'decrease_weight',
                        'dimension': f'blue_{dim}',
                        'current_weight': current_weight,
                        'suggested_weight': max(0.1, current_weight - 0.05),
                        'reason': f'{dim}维度与预测效果负相关性强(r={corr:.3f})'
                    })
        
        analysis['optimization_suggestions'] = suggestions
        
        return analysis
    
    def optimize_weights(self, auto_apply: bool = False) -> Dict:
        """基于复盘分析优化权重"""
        print("=" * 60)
        print("🔄 开始权重优化分析...")
        print("=" * 60)
        
        # 分析维度表现
        analysis = self.analyze_dimension_performance()
        
        if not analysis:
            print("❌ 没有足够的历史数据进行分析")
            return {}
        
        print(f"📊 整体表现分析：")
        perf = analysis['overall_performance']
        print(f"   平均红球命中: {perf['avg_red_hits']:.2f}个")
        print(f"   平均蓝球命中: {perf['avg_blue_hits']:.2f}个")
        print(f"   平均最佳得分: {perf['avg_best_score']:.1f}分")
        print(f"   分析期数: {perf['periods_analyzed']}期")
        
        print(f"\n🔍 维度相关性分析：")
        print("红球维度：")
        for dim, corr in analysis['dimension_correlation']['red_dimensions'].items():
            print(f"   {dim}: {corr:+.3f} ({'正相关' if corr > 0 else '负相关'})")
        
        print("蓝球维度：")
        for dim, corr in analysis['dimension_correlation']['blue_dimensions'].items():
            print(f"   {dim}: {corr:+.3f} ({'正相关' if corr > 0 else '负相关'})")
        
        # 显示优化建议
        suggestions = analysis['optimization_suggestions']
        if suggestions:
            print(f"\n💡 优化建议 ({len(suggestions)}项)：")
            for i, suggestion in enumerate(suggestions, 1):
                print(f"{i}. {suggestion['dimension']}: {suggestion['current_weight']:.3f} → {suggestion['suggested_weight']:.3f}")
                print(f"   原因: {suggestion['reason']}")
        else:
            print("\n✅ 当前权重配置已经较为理想，无需调整")
        
        # 应用优化
        if auto_apply and suggestions:
            new_weights = self.current_weights.copy()
            
            for suggestion in suggestions:
                dimension = suggestion['dimension']
                new_weight = suggestion['suggested_weight']
                
                if dimension.startswith('red_'):
                    dim_name = dimension[4:]  # 去掉'red_'前缀
                    new_weights['red_weights'][dim_name] = new_weight
                elif dimension.startswith('blue_'):
                    dim_name = dimension[5:]  # 去掉'blue_'前缀
                    new_weights['blue_weights'][dim_name] = new_weight
            
            # 归一化权重
            red_total = sum(new_weights['red_weights'].values())
            blue_total = sum(new_weights['blue_weights'].values())
            
            for dim in new_weights['red_weights']:
                new_weights['red_weights'][dim] /= red_total
            for dim in new_weights['blue_weights']:
                new_weights['blue_weights'][dim] /= blue_total
            
            # 应用新权重
            old_weights = self.current_weights.copy()
            self.current_weights = new_weights
            
            # 记录权重变更历史
            weight_change_record = {
                'timestamp': datetime.now().isoformat(),
                'old_weights': old_weights,
                'new_weights': new_weights,
                'analysis_periods': perf['periods_analyzed'],
                'avg_performance_before': perf['avg_best_score'],
                'suggestions_applied': len(suggestions)
            }
            
            self.weights_history.append(weight_change_record)
            
            # 保存权重历史
            with open(self.weights_history_file, 'w', encoding='utf-8') as f:
                json.dump(self.weights_history, f, ensure_ascii=False, indent=2)
            
            print(f"\n✅ 已自动应用 {len(suggestions)} 项优化建议")
            print("新的权重配置：")
            print("红球权重:", {k: f"{v:.3f}" for k, v in new_weights['red_weights'].items()})
            print("蓝球权重:", {k: f"{v:.3f}" for k, v in new_weights['blue_weights'].items()})
        
        return analysis
    
    def get_current_weights(self) -> Dict:
        """获取当前优化后的权重"""
        return self.current_weights.copy()
    
    def generate_backtest_report(self) -> str:
        """生成复盘分析报告"""
        report_lines = []
        report_lines.append("=" * 80)
        report_lines.append("🎯 双色球预测系统复盘分析报告")
        report_lines.append("=" * 80)
        report_lines.append(f"生成时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}")
        
        if not self.prediction_history:
            report_lines.append("\n❌ 暂无预测历史数据")
            return "\n".join(report_lines)
        
        # 统计总体数据
        total_predictions = len(self.prediction_history)
        predictions_with_results = len([r for r in self.prediction_history if r.get('actual_result')])
        
        report_lines.append(f"\n📊 基础统计:")
        report_lines.append(f"   总预测期数: {total_predictions}")
        report_lines.append(f"   已开奖期数: {predictions_with_results}")
        report_lines.append(f"   待开奖期数: {total_predictions - predictions_with_results}")
        
        if predictions_with_results > 0:
            # 计算命中率统计
            red_hits_total = 0
            blue_hits_total = 0
            max_red_hits = 0
            max_blue_hits = 0
            best_scores = []
            
            for record in self.prediction_history:
                if record.get('accuracy_scores'):
                    scores = record['accuracy_scores']
                    red_hits_total += scores['best_red_match']
                    blue_hits_total += scores['best_blue_match']
                    max_red_hits = max(max_red_hits, scores['best_red_match'])
                    max_blue_hits = max(max_blue_hits, scores['best_blue_match'])
                    best_scores.append(scores['best_total_score'])
            
            avg_red_hits = red_hits_total / predictions_with_results
            avg_blue_hits = blue_hits_total / predictions_with_results
            avg_best_score = np.mean(best_scores) if best_scores else 0
            
            report_lines.append(f"\n🎯 预测表现:")
            report_lines.append(f"   平均红球命中: {avg_red_hits:.2f}个")
            report_lines.append(f"   平均蓝球命中: {avg_blue_hits:.2f}个")
            report_lines.append(f"   最高红球命中: {max_red_hits}个")
            report_lines.append(f"   最高蓝球命中: {max_blue_hits}个")
            report_lines.append(f"   平均最佳得分: {avg_best_score:.1f}分")
        
        # 权重优化历史
        if self.weights_history:
            report_lines.append(f"\n⚖️ 权重优化历史 ({len(self.weights_history)}次):")
            for i, change in enumerate(self.weights_history[-3:], 1):  # 显示最近3次
                timestamp = change['timestamp'][:10]
                suggestions = change.get('suggestions_applied', 0)
                report_lines.append(f"   {timestamp}: 应用{suggestions}项建议")
        
        # 最新的分析结果
        if predictions_with_results >= 5:
            analysis = self.analyze_dimension_performance(recent_periods=10)
            if analysis and analysis.get('optimization_suggestions'):
                suggestions = analysis['optimization_suggestions']
                report_lines.append(f"\n💡 当前优化建议 ({len(suggestions)}项):")
                for suggestion in suggestions[:3]:  # 显示前3项
                    report_lines.append(f"   {suggestion['dimension']}: {suggestion['reason']}")
        
        report_lines.append("\n" + "=" * 80)
        
        # 保存报告
        report_content = "\n".join(report_lines)
        report_file = os.path.join(self.backtest_dir, f"backtest_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"📋 复盘报告已保存: {report_file}")
        
        return report_content

# 示例使用
if __name__ == "__main__":
    # 创建复盘优化器实例
    optimizer = BacktestOptimizer()
    
    # 模拟记录一些预测结果（用于测试）
    test_prediction = {
        'issue_number': '2024001',
        'combinations': [
            {
                'strategy': '六维融合核心策略',
                'red_balls': [3, 7, 12, 18, 25, 32],
                'blue_ball': 8
            },
            {
                'strategy': '六维融合平衡策略',
                'red_balls': [5, 11, 16, 21, 28, 33],
                'blue_ball': 15
            }
        ]
    }
    
    # 记录预测
    optimizer.record_prediction_result(test_prediction)
    
    # 模拟开奖结果更新
    optimizer.update_actual_result('2024001', [3, 12, 18, 22, 25, 30], 8)
    
    # 执行权重优化
    analysis = optimizer.optimize_weights(auto_apply=True)
    
    # 生成复盘报告
    report = optimizer.generate_backtest_report()
    print(report)