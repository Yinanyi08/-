# -*- coding: utf-8 -*-
"""
智能权重优化器
使用机器学习算法自动优化各维度权重配置
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import ParameterGrid
from sklearn.metrics import mean_squared_error
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import json
import os
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class IntelligentWeightOptimizer:
    """智能权重优化器"""
    
    def __init__(self, data_manager=None):
        self.data_manager = data_manager
        self.optimization_history = []
        self.best_weights = None
        self.best_score = -np.inf
        
        # 权重约束
        self.red_weight_constraints = {
            'miss_data': (0.10, 0.40),     # 遗漏数据权重范围
            'wuxing': (0.10, 0.30),        # 五行分析权重范围
            'big_small': (0.10, 0.30),     # 大小走势权重范围
            'odd_even': (0.10, 0.30),      # 奇偶走势权重范围
            'deep_learning': (0.05, 0.25)  # 深度学习权重范围
        }
        
        self.blue_weight_constraints = {
            'miss_data': (0.30, 0.70),     # 遗漏数据权重范围
            'distribution': (0.15, 0.45),  # 分布分析权重范围
            'deep_learning': (0.10, 0.35)  # 深度学习权重范围
        }
    
    def generate_weight_combinations(self, grid_size: int = 5) -> List[Dict]:
        """生成权重组合网格"""
        # 红球权重网格
        red_grid = {}
        for dim, (min_val, max_val) in self.red_weight_constraints.items():
            red_grid[dim] = np.linspace(min_val, max_val, grid_size)
        
        # 蓝球权重网格
        blue_grid = {}
        for dim, (min_val, max_val) in self.blue_weight_constraints.items():
            blue_grid[dim] = np.linspace(min_val, max_val, grid_size)
        
        weight_combinations = []
        
        # 生成所有可能的红球权重组合
        for red_weights in ParameterGrid(red_grid):
            # 归一化红球权重
            red_total = sum(red_weights.values())
            red_normalized = {k: v/red_total for k, v in red_weights.items()}
            
            # 生成所有可能的蓝球权重组合
            for blue_weights in ParameterGrid(blue_grid):
                # 归一化蓝球权重
                blue_total = sum(blue_weights.values())
                blue_normalized = {k: v/blue_total for k, v in blue_weights.items()}
                
                weight_combinations.append({
                    'red_weights': red_normalized,
                    'blue_weights': blue_normalized
                })
        
        return weight_combinations
    
    def evaluate_weight_performance(self, weights: Dict, historical_data: List[Dict]) -> float:
        """评估权重配置的性能"""
        if not historical_data:
            return 0.0
        
        total_score = 0
        valid_records = 0
        
        for record in historical_data:
            if not record.get('actual_result') or not record.get('predicted_combinations'):
                continue
            
            actual_red = set(record['actual_result']['red_balls'])
            actual_blue = record['actual_result']['blue_ball']
            
            # 计算使用当前权重的预测得分
            best_combo_score = 0
            
            for combo in record['predicted_combinations']:
                if 'red_balls' not in combo or 'blue_ball' not in combo:
                    continue
                
                predicted_red = set(combo['red_balls'])
                predicted_blue = combo['blue_ball']
                
                # 计算命中得分
                red_hits = len(predicted_red.intersection(actual_red))
                blue_hit = 1 if predicted_blue == actual_blue else 0
                
                # 基于权重调整得分
                weight_adjusted_score = self._calculate_weighted_score(
                    red_hits, blue_hit, weights
                )
                
                best_combo_score = max(best_combo_score, weight_adjusted_score)
            
            total_score += best_combo_score
            valid_records += 1
        
        return total_score / valid_records if valid_records > 0 else 0.0
    
    def _calculate_weighted_score(self, red_hits: int, blue_hit: int, weights: Dict) -> float:
        """基于权重计算调整后的得分"""
        # 基础得分
        base_score = red_hits * 10 + blue_hit * 20
        
        # 权重调整因子
        red_weight_sum = sum(weights['red_weights'].values())
        blue_weight_sum = sum(weights['blue_weights'].values())
        
        # 根据权重分布调整得分
        red_adjustment = 1.0 + (red_weight_sum - 1.0) * 0.5  # 权重越集中，调整越大
        blue_adjustment = 1.0 + (blue_weight_sum - 1.0) * 0.5
        
        adjusted_score = (red_hits * 10 * red_adjustment + 
                         blue_hit * 20 * blue_adjustment)
        
        return adjusted_score
    
    def grid_search_optimization(self, historical_data: List[Dict], 
                               grid_size: int = 3) -> Dict:
        """网格搜索优化"""
        print(f"🔍 开始网格搜索优化 (网格大小: {grid_size})")
        
        weight_combinations = self.generate_weight_combinations(grid_size)
        print(f"生成 {len(weight_combinations)} 个权重组合")
        
        best_weights = None
        best_score = -np.inf
        optimization_results = []
        
        for i, weights in enumerate(weight_combinations):
            score = self.evaluate_weight_performance(weights, historical_data)
            
            optimization_results.append({
                'weights': weights,
                'score': score,
                'rank': 0  # 稍后计算
            })
            
            if score > best_score:
                best_score = score
                best_weights = weights
            
            if (i + 1) % 100 == 0:
                print(f"已评估 {i + 1}/{len(weight_combinations)} 个组合")
        
        # 对结果排序并添加排名
        optimization_results.sort(key=lambda x: x['score'], reverse=True)
        for i, result in enumerate(optimization_results):
            result['rank'] = i + 1
        
        print(f"✅ 网格搜索完成")
        print(f"最佳得分: {best_score:.3f}")
        print(f"最佳权重:")
        print(f"  红球: {json.dumps(best_weights['red_weights'], indent=2)}")
        print(f"  蓝球: {json.dumps(best_weights['blue_weights'], indent=2)}")
        
        return {
            'best_weights': best_weights,
            'best_score': best_score,
            'all_results': optimization_results[:20],  # 返回前20个结果
            'total_combinations_tested': len(weight_combinations)
        }
    
    def bayesian_optimization(self, historical_data: List[Dict], 
                            n_iterations: int = 50) -> Dict:
        """贝叶斯优化（简化版）"""
        print(f"🎯 开始贝叶斯优化 (迭代次数: {n_iterations})")
        
        # 将权重参数化为向量
        def weights_to_vector(weights):
            return np.array([
                weights['red_weights']['miss_data'],
                weights['red_weights']['wuxing'],
                weights['red_weights']['big_small'],
                weights['red_weights']['odd_even'],
                weights['red_weights']['deep_learning'],
                weights['blue_weights']['miss_data'],
                weights['blue_weights']['distribution'],
                weights['blue_weights']['deep_learning']
            ])
        
        def vector_to_weights(vector):
            # 归一化红球权重
            red_sum = sum(vector[:5])
            red_normalized = vector[:5] / red_sum
            
            # 归一化蓝球权重
            blue_sum = sum(vector[5:])
            blue_normalized = vector[5:] / blue_sum
            
            return {
                'red_weights': {
                    'miss_data': red_normalized[0],
                    'wuxing': red_normalized[1],
                    'big_small': red_normalized[2],
                    'odd_even': red_normalized[3],
                    'deep_learning': red_normalized[4]
                },
                'blue_weights': {
                    'miss_data': blue_normalized[0],
                    'distribution': blue_normalized[1],
                    'deep_learning': blue_normalized[2]
                }
            }
        
        # 随机初始化
        X_samples = []
        y_samples = []
        
        for _ in range(10):  # 初始随机采样
            # 在约束范围内随机生成权重
            red_weights = np.random.uniform(0.1, 0.4, 5)
            blue_weights = np.random.uniform(0.2, 0.5, 3)
            
            vector = np.concatenate([red_weights, blue_weights])
            weights = vector_to_weights(vector)
            score = self.evaluate_weight_performance(weights, historical_data)
            
            X_samples.append(weights_to_vector(weights))
            y_samples.append(score)
        
        X_samples = np.array(X_samples)
        y_samples = np.array(y_samples)
        
        best_score = max(y_samples)
        best_idx = np.argmax(y_samples)
        best_weights = vector_to_weights(X_samples[best_idx])
        
        # 简化的贝叶斯优化（使用随机森林作为代理模型）
        for iteration in range(n_iterations - 10):
            # 训练代理模型
            rf = RandomForestRegressor(n_estimators=50, random_state=42)
            rf.fit(X_samples, y_samples)
            
            # 生成候选点
            candidates = []
            for _ in range(100):
                red_weights = np.random.uniform(0.1, 0.4, 5)
                blue_weights = np.random.uniform(0.2, 0.5, 3)
                vector = np.concatenate([red_weights, blue_weights])
                candidates.append(vector)
            
            candidates = np.array(candidates)
            
            # 预测候选点的性能
            predictions = rf.predict(candidates)
            
            # 选择最有前景的候选点
            best_candidate_idx = np.argmax(predictions)
            next_weights_vector = candidates[best_candidate_idx]
            next_weights = vector_to_weights(next_weights_vector)
            
            # 评估真实性能
            next_score = self.evaluate_weight_performance(next_weights, historical_data)
            
            # 更新样本
            X_samples = np.vstack([X_samples, next_weights_vector])
            y_samples = np.append(y_samples, next_score)
            
            # 更新最佳结果
            if next_score > best_score:
                best_score = next_score
                best_weights = next_weights
            
            if (iteration + 1) % 10 == 0:
                print(f"迭代 {iteration + 1}/{n_iterations - 10}, 当前最佳得分: {best_score:.3f}")
        
        print(f"✅ 贝叶斯优化完成")
        print(f"最佳得分: {best_score:.3f}")
        
        return {
            'best_weights': best_weights,
            'best_score': best_score,
            'optimization_method': 'bayesian',
            'iterations': n_iterations
        }
    
    def genetic_algorithm_optimization(self, historical_data: List[Dict],
                                     population_size: int = 50,
                                     generations: int = 30) -> Dict:
        """遗传算法优化"""
        print(f"🧬 开始遗传算法优化 (种群大小: {population_size}, 代数: {generations})")
        
        def create_individual():
            """创建个体（权重配置）"""
            red_weights = np.random.uniform(0.1, 0.4, 5)
            blue_weights = np.random.uniform(0.2, 0.5, 3)
            
            # 归一化
            red_weights = red_weights / np.sum(red_weights)
            blue_weights = blue_weights / np.sum(blue_weights)
            
            return {
                'red_weights': {
                    'miss_data': red_weights[0],
                    'wuxing': red_weights[1],
                    'big_small': red_weights[2],
                    'odd_even': red_weights[3],
                    'deep_learning': red_weights[4]
                },
                'blue_weights': {
                    'miss_data': blue_weights[0],
                    'distribution': blue_weights[1],
                    'deep_learning': blue_weights[2]
                }
            }
        
        def mutate(individual, mutation_rate=0.1):
            """变异操作"""
            if np.random.random() < mutation_rate:
                # 随机选择一个维度进行变异
                if np.random.random() < 0.5:  # 变异红球权重
                    keys = list(individual['red_weights'].keys())
                    key = np.random.choice(keys)
                    individual['red_weights'][key] += np.random.normal(0, 0.05)
                    individual['red_weights'][key] = max(0.05, min(0.5, individual['red_weights'][key]))
                    
                    # 重新归一化
                    total = sum(individual['red_weights'].values())
                    for k in individual['red_weights']:
                        individual['red_weights'][k] /= total
                else:  # 变异蓝球权重
                    keys = list(individual['blue_weights'].keys())
                    key = np.random.choice(keys)
                    individual['blue_weights'][key] += np.random.normal(0, 0.05)
                    individual['blue_weights'][key] = max(0.1, min(0.7, individual['blue_weights'][key]))
                    
                    # 重新归一化
                    total = sum(individual['blue_weights'].values())
                    for k in individual['blue_weights']:
                        individual['blue_weights'][k] /= total
            
            return individual
        
        def crossover(parent1, parent2):
            """交叉操作"""
            child = {}
            
            # 红球权重交叉
            child['red_weights'] = {}
            for key in parent1['red_weights']:
                if np.random.random() < 0.5:
                    child['red_weights'][key] = parent1['red_weights'][key]
                else:
                    child['red_weights'][key] = parent2['red_weights'][key]
            
            # 蓝球权重交叉
            child['blue_weights'] = {}
            for key in parent1['blue_weights']:
                if np.random.random() < 0.5:
                    child['blue_weights'][key] = parent1['blue_weights'][key]
                else:
                    child['blue_weights'][key] = parent2['blue_weights'][key]
            
            # 归一化
            red_total = sum(child['red_weights'].values())
            blue_total = sum(child['blue_weights'].values())
            
            for key in child['red_weights']:
                child['red_weights'][key] /= red_total
            for key in child['blue_weights']:
                child['blue_weights'][key] /= blue_total
            
            return child
        
        # 初始化种群
        population = [create_individual() for _ in range(population_size)]
        
        best_score = -np.inf
        best_individual = None
        score_history = []
        
        for generation in range(generations):
            # 评估种群
            fitness_scores = []
            for individual in population:
                score = self.evaluate_weight_performance(individual, historical_data)
                fitness_scores.append(score)
                
                if score > best_score:
                    best_score = score
                    best_individual = individual.copy()
            
            avg_score = np.mean(fitness_scores)
            score_history.append({'generation': generation, 'best': best_score, 'avg': avg_score})
            
            # 选择（轮盘赌选择）
            fitness_scores = np.array(fitness_scores)
            fitness_scores = fitness_scores - np.min(fitness_scores) + 1e-6  # 确保非负
            probabilities = fitness_scores / np.sum(fitness_scores)
            
            new_population = []
            
            # 精英选择 - 保留最好的10%
            elite_count = max(1, population_size // 10)
            elite_indices = np.argsort(fitness_scores)[-elite_count:]
            for idx in elite_indices:
                new_population.append(population[idx].copy())
            
            # 生成剩余个体
            while len(new_population) < population_size:
                # 选择父母
                parent1_idx = np.random.choice(len(population), p=probabilities)
                parent2_idx = np.random.choice(len(population), p=probabilities)
                
                # 交叉
                child = crossover(population[parent1_idx], population[parent2_idx])
                
                # 变异
                child = mutate(child)
                
                new_population.append(child)
            
            population = new_population
            
            if (generation + 1) % 10 == 0:
                print(f"第 {generation + 1} 代, 最佳得分: {best_score:.3f}, 平均得分: {avg_score:.3f}")
        
        print(f"✅ 遗传算法优化完成")
        print(f"最佳得分: {best_score:.3f}")
        
        return {
            'best_weights': best_individual,
            'best_score': best_score,
            'optimization_method': 'genetic_algorithm',
            'score_history': score_history,
            'generations': generations
        }
    
    def comprehensive_optimization(self, historical_data: List[Dict]) -> Dict:
        """综合优化（结合多种方法）"""
        print("🚀 开始综合优化...")
        
        results = {}
        
        # 1. 网格搜索（粗搜索）
        print("\n第一阶段：网格搜索")
        grid_result = self.grid_search_optimization(historical_data, grid_size=3)
        results['grid_search'] = grid_result
        
        # 2. 遗传算法优化
        print("\n第二阶段：遗传算法优化")
        ga_result = self.genetic_algorithm_optimization(historical_data, 
                                                       population_size=30, 
                                                       generations=20)
        results['genetic_algorithm'] = ga_result
        
        # 3. 贝叶斯优化（精细搜索）
        print("\n第三阶段：贝叶斯优化")
        bayesian_result = self.bayesian_optimization(historical_data, n_iterations=30)
        results['bayesian'] = bayesian_result
        
        # 比较结果
        methods = ['grid_search', 'genetic_algorithm', 'bayesian']
        best_method = max(methods, key=lambda x: results[x]['best_score'])
        
        print(f"\n🏆 综合优化结果:")
        for method in methods:
            score = results[method]['best_score']
            print(f"  {method}: {score:.3f}")
        
        print(f"\n最佳方法: {best_method} (得分: {results[best_method]['best_score']:.3f})")
        
        final_result = {
            'best_method': best_method,
            'best_weights': results[best_method]['best_weights'],
            'best_score': results[best_method]['best_score'],
            'all_methods_results': results,
            'optimization_timestamp': datetime.now().isoformat()
        }
        
        # 保存优化历史
        self.optimization_history.append(final_result)
        
        return final_result
    
    def save_optimization_results(self, results: Dict, filename: str = None):
        """保存优化结果"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"weight_optimization_{timestamp}.json"
        
        filepath = os.path.join("data", "backtest", filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 优化结果已保存: {filepath}")

# 示例使用
if __name__ == "__main__":
    # 创建权重优化器
    optimizer = IntelligentWeightOptimizer()
    
    # 模拟历史数据
    sample_historical_data = [
        {
            'predicted_combinations': [
                {'red_balls': [3, 7, 12, 18, 25, 32], 'blue_ball': 8},
                {'red_balls': [5, 11, 16, 21, 28, 33], 'blue_ball': 15}
            ],
            'actual_result': {
                'red_balls': [3, 12, 18, 22, 25, 30],
                'blue_ball': 8
            }
        }
    ]
    
    # 执行综合优化
    results = optimizer.comprehensive_optimization(sample_historical_data)
    
    # 保存结果
    optimizer.save_optimization_results(results)