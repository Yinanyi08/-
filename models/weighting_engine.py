#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
动态加权引擎模块
"""

import random
from typing import List, Dict, Tuple, Optional


class WeightingEngine:
    """动态加权引擎"""
    
    def __init__(self):
        """初始化加权引擎"""
        pass
    
    def determine_combination_framework(self, macro_trend: str) -> Dict[str, int]:
        """
        根据宏观趋势确定组合框架
        
        Args:
            macro_trend: 宏观趋势类型
            
        Returns:
            Dict: 组合框架
        """
        if "热码强延续期" in macro_trend:
            framework = {"cold": 1, "warm": 2, "hot": 3}
        elif "冷码回补期" in macro_trend:
            framework = {"cold": 3, "warm": 2, "hot": 1}
        elif "均衡震荡期" in macro_trend:
            framework = {"cold": 2, "warm": 2, "hot": 2}
        elif "偏热震荡期" in macro_trend:
            framework = {"cold": 1, "warm": 3, "hot": 2}
        elif "偏冷震荡期" in macro_trend:
            framework = {"cold": 3, "warm": 1, "hot": 2}
        else:
            # 默认框架
            framework = {"cold": 1, "warm": 3, "hot": 2}
        
        return framework
    
    def apply_micro_weights(self, weighted_pools: Dict, micro_trend: str, 
                          last_issue_data: Optional[Dict] = None) -> Dict:
        """
        应用微观权重调整
        
        Args:
            weighted_pools: 加权号码池
            micro_trend: 微观趋势
            last_issue_data: 上一期开奖数据
            
        Returns:
            Dict: 调整后的加权号码池
        """
        # 如果连号趋势强，优先选择能构成连号的号码
        if "连号" in micro_trend:
            # 简化处理：增加相邻号码的权重
            pass
        
        # 如果重号概率高，优先考虑上一期号码
        if "重号" in micro_trend and last_issue_data:
            last_red = last_issue_data['red']
            for ball in last_red:
                # 如果上期号码在当前合理池中，提高其优先级
                if ball in weighted_pools['red']['hot']:
                    if ball in weighted_pools['red']['hot']:
                        weighted_pools['red']['hot'].remove(ball)
                        weighted_pools['red']['hot'].insert(0, ball)
        
        return weighted_pools
    
    def integrate_seed_numbers(self, weighted_pools: Dict, seed_numbers: Optional[List[int]]) -> Dict:
        """
        整合种子号码
        
        Args:
            weighted_pools: 加权号码池
            seed_numbers: 种子号码
            
        Returns:
            Dict: 整合后的加权号码池
        """
        if not seed_numbers:
            return weighted_pools
        
        # 将种子号码移到各自池的前面以提高优先级
        for ball in seed_numbers:
            if 1 <= ball <= 33:  # 红球范围
                # 检查在哪个池中
                if ball in weighted_pools['red']['cold']:
                    weighted_pools['red']['cold'].remove(ball)
                    weighted_pools['red']['cold'].insert(0, ball)
                elif ball in weighted_pools['red']['warm']:
                    weighted_pools['red']['warm'].remove(ball)
                    weighted_pools['red']['warm'].insert(0, ball)
                elif ball in weighted_pools['red']['hot']:
                    weighted_pools['red']['hot'].remove(ball)
                    weighted_pools['red']['hot'].insert(0, ball)
        
        return weighted_pools
    
    def generate_weighted_combinations(self, framework: Dict, weighted_pools: Dict, 
                                     seed_numbers: Optional[List[int]] = None, 
                                     num_combinations: int = 5) -> List[Dict]:
        """
        生成加权组合
        
        Args:
            framework: 组合框架
            weighted_pools: 加权号码池
            seed_numbers: 种子号码
            num_combinations: 生成组合数量
            
        Returns:
            List[Dict]: 加权组合列表
        """
        combinations = []
        
        for i in range(num_combinations):
            # 生成红球组合
            red_combination = []
            
            # 如果有种子号码，优先使用
            if seed_numbers:
                red_combination.extend([n for n in seed_numbers if 1 <= n <= 33])
            
            # 根据框架选择号码
            for pool_type, count in framework.items():
                available_balls = weighted_pools['red'][pool_type].copy()
                needed_count = count - len([n for n in red_combination 
                                          if n in available_balls])
                
                # 确保不重复选择
                available_balls = [n for n in available_balls 
                                 if n not in red_combination]
                
                if len(available_balls) >= needed_count and needed_count > 0:
                    # 优先选择前面的号码（权重更高）
                    selected = available_balls[:needed_count]
                    red_combination.extend(selected)
                elif needed_count > 0:
                    # 如果号码不足，从其他池中补充
                    all_balls = []
                    for pt in ['cold', 'warm', 'hot']:
                        all_balls.extend([n for n in weighted_pools['red'][pt] 
                                        if n not in red_combination])
                    
                    if len(all_balls) >= needed_count:
                        selected = all_balls[:needed_count]
                        red_combination.extend(selected)
            
            # 确保正好6个红球
            if len(red_combination) > 6:
                red_combination = red_combination[:6]
            elif len(red_combination) < 6:
                # 补充随机号码
                remaining = [n for n in range(1, 34) if n not in red_combination]
                needed = 6 - len(red_combination)
                if len(remaining) >= needed:
                    red_combination.extend(random.sample(remaining, needed))
            
            red_combination = sorted(red_combination)
            
            # 选择蓝球
            blue_ball = None
            for pool_type, count in framework.items():
                if weighted_pools['blue'][pool_type]:
                    # 优先选择前面的号码（权重更高）
                    blue_ball = weighted_pools['blue'][pool_type][0]
                    break
            
            if not blue_ball:
                blue_ball = random.choice(range(1, 17))
            
            # 生成策略说明
            strategy = f"[{framework['cold']}冷+{framework['warm']}温+{framework['hot']}热]"
            # 这里可以添加更多策略说明
            
            combinations.append({
                'red': red_combination,
                'blue': blue_ball,
                'strategy': strategy
            })
        
        return combinations
    
    def dynamic_weighting_process(self, macro_trend: str, micro_trend: str, 
                                pools: Dict, seed_numbers: Optional[List[int]] = None,
                                last_issue_data: Optional[Dict] = None) -> Dict:
        """
        动态加权完整流程
        
        Args:
            macro_trend: 宏观趋势
            micro_trend: 微观趋势
            pools: 号码池
            seed_numbers: 种子号码
            last_issue_data: 上一期开奖数据
            
        Returns:
            Dict: 加权结果
        """
        # 1. 确定组合框架
        framework = self.determine_combination_framework(macro_trend)
        
        # 2. 创建加权号码池副本
        weighted_pools = {
            'red': {
                'cold': pools['cold_pool']['red'].copy(),
                'warm': pools['warm_pool']['red'].copy(),
                'hot': pools['hot_pool']['red'].copy()
            },
            'blue': {
                'cold': pools['cold_pool']['blue'].copy(),
                'warm': pools['warm_pool']['blue'].copy(),
                'hot': pools['hot_pool']['blue'].copy()
            }
        }
        
        # 3. 应用微观权重
        weighted_pools = self.apply_micro_weights(weighted_pools, micro_trend, last_issue_data)
        
        # 4. 整合种子号码
        weighted_pools = self.integrate_seed_numbers(weighted_pools, seed_numbers)
        
        # 5. 生成加权组合
        combinations = self.generate_weighted_combinations(
            framework, weighted_pools, seed_numbers
        )
        
        return {
            'framework': framework,
            'weighted_pools': weighted_pools,
            'combinations': combinations
        }


def main():
    """主函数 - 动态加权引擎示例"""
    print("动态加权引擎示例")
    
    # 创建引擎
    engine = WeightingEngine()
    
    # 示例数据
    macro_trend = "热码强延续期"
    micro_trend = "近期二连号表现极度活跃；重号概率走高"
    
    pools = {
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
    
    seed_numbers = [7, 12, 23]
    last_issue_data = {
        'red': [6, 11, 12, 19, 23, 30],
        'blue': 7
    }
    
    # 执行动态加权流程
    result = engine.dynamic_weighting_process(
        macro_trend, micro_trend, pools, seed_numbers, last_issue_data
    )
    
    print(f"组合框架: {result['framework']}")
    print(f"生成组合数: {len(result['combinations'])}")
    
    for i, combo in enumerate(result['combinations'], 1):
        red_str = ' '.join([f"{n:02d}" for n in combo['red']])
        print(f"组合 {i}: {red_str} + {combo['blue']:02d} ({combo['strategy']})")


if __name__ == "__main__":
    main()