# -*- coding: utf-8 -*-
"""
双色球开奖结果数据管理器
负责收集、存储和管理历史开奖数据以及预测结果
"""

import json
import csv
import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import os
import sqlite3
from bs4 import BeautifulSoup
import time

class LotteryDataManager:
    """双色球数据管理器"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.db_path = os.path.join(data_dir, "lottery_results.db")
        self.results_csv = os.path.join(data_dir, "lottery_results.csv")
        self.predictions_db = os.path.join(data_dir, "predictions.db")
        
        # 确保目录存在
        os.makedirs(data_dir, exist_ok=True)
        
        # 初始化数据库
        self._init_databases()
    
    def _init_databases(self):
        """初始化数据库"""
        # 开奖结果数据库
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS lottery_results (
                    issue_number TEXT PRIMARY KEY,
                    draw_date TEXT NOT NULL,
                    red_ball_1 INTEGER,
                    red_ball_2 INTEGER,
                    red_ball_3 INTEGER,
                    red_ball_4 INTEGER,
                    red_ball_5 INTEGER,
                    red_ball_6 INTEGER,
                    blue_ball INTEGER,
                    total_sales INTEGER,
                    pool_amount INTEGER,
                    first_prize_count INTEGER,
                    first_prize_amount INTEGER,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 创建索引
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_draw_date ON lottery_results(draw_date)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_issue_number ON lottery_results(issue_number)')
        
        # 预测结果数据库
        with sqlite3.connect(self.predictions_db) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS prediction_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    issue_number TEXT NOT NULL,
                    prediction_date TEXT NOT NULL,
                    strategy_name TEXT,
                    predicted_red_1 INTEGER,
                    predicted_red_2 INTEGER,
                    predicted_red_3 INTEGER,
                    predicted_red_4 INTEGER,
                    predicted_red_5 INTEGER,
                    predicted_red_6 INTEGER,
                    predicted_blue INTEGER,
                    weights_used TEXT,
                    actual_red_1 INTEGER,
                    actual_red_2 INTEGER,
                    actual_red_3 INTEGER,
                    actual_red_4 INTEGER,
                    actual_red_5 INTEGER,
                    actual_red_6 INTEGER,
                    actual_blue INTEGER,
                    red_hits INTEGER,
                    blue_hit INTEGER,
                    total_score INTEGER,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 创建索引
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_pred_issue ON prediction_records(issue_number)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_pred_date ON prediction_records(prediction_date)')
    
    def add_lottery_result(self, issue_number: str, draw_date: str, 
                          red_balls: List[int], blue_ball: int,
                          total_sales: int = 0, pool_amount: int = 0,
                          first_prize_count: int = 0, first_prize_amount: int = 0) -> bool:
        """添加开奖结果"""
        try:
            # 确保红球已排序
            red_balls_sorted = sorted(red_balls)
            
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT OR REPLACE INTO lottery_results 
                    (issue_number, draw_date, red_ball_1, red_ball_2, red_ball_3, 
                     red_ball_4, red_ball_5, red_ball_6, blue_ball, total_sales, 
                     pool_amount, first_prize_count, first_prize_amount)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (issue_number, draw_date, *red_balls_sorted, blue_ball,
                      total_sales, pool_amount, first_prize_count, first_prize_amount))
                
                conn.commit()
            
            print(f"✓ 已添加开奖结果: {issue_number} - {red_balls_sorted} + {blue_ball}")
            return True
            
        except Exception as e:
            print(f"❌ 添加开奖结果失败: {e}")
            return False
    
    def get_latest_issue_number(self) -> Optional[str]:
        """获取最新期号"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT issue_number FROM lottery_results ORDER BY draw_date DESC LIMIT 1')
                result = cursor.fetchone()
                return result[0] if result else None
        except Exception as e:
            print(f"获取最新期号失败: {e}")
            return None
    
    def get_lottery_result(self, issue_number: str) -> Optional[Dict]:
        """获取指定期号的开奖结果"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT issue_number, draw_date, 
                           red_ball_1, red_ball_2, red_ball_3, red_ball_4, red_ball_5, red_ball_6,
                           blue_ball, total_sales, pool_amount, first_prize_count, first_prize_amount
                    FROM lottery_results WHERE issue_number = ?
                ''', (issue_number,))
                
                result = cursor.fetchone()
                if result:
                    return {
                        'issue_number': result[0],
                        'draw_date': result[1],
                        'red_balls': [result[2], result[3], result[4], result[5], result[6], result[7]],
                        'blue_ball': result[8],
                        'total_sales': result[9],
                        'pool_amount': result[10],
                        'first_prize_count': result[11],
                        'first_prize_amount': result[12]
                    }
                return None
        except Exception as e:
            print(f"获取开奖结果失败: {e}")
            return None
    
    def add_prediction_record(self, issue_number: str, strategy_name: str,
                            predicted_red: List[int], predicted_blue: int,
                            weights_used: Dict) -> bool:
        """添加预测记录"""
        try:
            prediction_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            weights_json = json.dumps(weights_used, ensure_ascii=False)
            
            # 确保红球已排序
            predicted_red_sorted = sorted(predicted_red)
            
            with sqlite3.connect(self.predictions_db) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO prediction_records 
                    (issue_number, prediction_date, strategy_name, 
                     predicted_red_1, predicted_red_2, predicted_red_3, 
                     predicted_red_4, predicted_red_5, predicted_red_6, 
                     predicted_blue, weights_used)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (issue_number, prediction_date, strategy_name,
                      *predicted_red_sorted, predicted_blue, weights_json))
                
                conn.commit()
            
            print(f"✓ 已添加预测记录: {issue_number} - {strategy_name}")
            return True
            
        except Exception as e:
            print(f"❌ 添加预测记录失败: {e}")
            return False
    
    def update_prediction_accuracy(self, issue_number: str, strategy_name: str,
                                 actual_red: List[int], actual_blue: int) -> bool:
        """更新预测准确率"""
        try:
            actual_red_sorted = sorted(actual_red)
            
            with sqlite3.connect(self.predictions_db) as conn:
                cursor = conn.cursor()
                
                # 获取预测记录
                cursor.execute('''
                    SELECT id, predicted_red_1, predicted_red_2, predicted_red_3,
                           predicted_red_4, predicted_red_5, predicted_red_6, predicted_blue
                    FROM prediction_records 
                    WHERE issue_number = ? AND strategy_name = ?
                ''', (issue_number, strategy_name))
                
                records = cursor.fetchall()
                
                for record in records:
                    record_id = record[0]
                    predicted_red = [record[1], record[2], record[3], record[4], record[5], record[6]]
                    predicted_blue = record[7]
                    
                    # 计算命中数
                    red_hits = len(set(predicted_red).intersection(set(actual_red)))
                    blue_hit = 1 if predicted_blue == actual_blue else 0
                    total_score = red_hits * 10 + blue_hit * 20
                    
                    # 更新记录
                    cursor.execute('''
                        UPDATE prediction_records 
                        SET actual_red_1=?, actual_red_2=?, actual_red_3=?,
                            actual_red_4=?, actual_red_5=?, actual_red_6=?,
                            actual_blue=?, red_hits=?, blue_hit=?, total_score=?
                        WHERE id=?
                    ''', (*actual_red_sorted, actual_blue, red_hits, blue_hit, total_score, record_id))
                
                conn.commit()
            
            print(f"✓ 已更新预测准确率: {issue_number} - {strategy_name}")
            return True
            
        except Exception as e:
            print(f"❌ 更新预测准确率失败: {e}")
            return False
    
    def get_prediction_accuracy_stats(self, recent_periods: int = 20) -> Dict:
        """获取预测准确率统计"""
        try:
            with sqlite3.connect(self.predictions_db) as conn:
                cursor = conn.cursor()
                
                # 获取最近N期有实际结果的预测记录
                cursor.execute('''
                    SELECT strategy_name, red_hits, blue_hit, total_score, issue_number
                    FROM prediction_records 
                    WHERE actual_blue IS NOT NULL
                    ORDER BY prediction_date DESC 
                    LIMIT ?
                ''', (recent_periods * 10,))  # 假设每期有10种策略
                
                records = cursor.fetchall()
                
                if not records:
                    return {}
                
                # 按策略分组统计
                strategy_stats = {}
                overall_stats = {
                    'total_predictions': len(records),
                    'avg_red_hits': 0,
                    'avg_blue_hits': 0,
                    'avg_total_score': 0,
                    'red_hit_distribution': {},
                    'blue_hit_rate': 0
                }
                
                total_red_hits = 0
                total_blue_hits = 0
                total_scores = 0
                red_hit_count = {}
                blue_hit_count = 0
                
                for record in records:
                    strategy, red_hits, blue_hit, total_score, issue = record
                    
                    # 策略统计
                    if strategy not in strategy_stats:
                        strategy_stats[strategy] = {
                            'count': 0,
                            'total_red_hits': 0,
                            'total_blue_hits': 0,
                            'total_score': 0,
                            'avg_red_hits': 0,
                            'avg_blue_hits': 0,
                            'avg_score': 0
                        }
                    
                    strategy_stats[strategy]['count'] += 1
                    strategy_stats[strategy]['total_red_hits'] += red_hits
                    strategy_stats[strategy]['total_blue_hits'] += blue_hit
                    strategy_stats[strategy]['total_score'] += total_score
                    
                    # 总体统计
                    total_red_hits += red_hits
                    total_blue_hits += blue_hit
                    total_scores += total_score
                    
                    red_hit_count[red_hits] = red_hit_count.get(red_hits, 0) + 1
                    blue_hit_count += blue_hit
                
                # 计算平均值
                for strategy in strategy_stats:
                    stats = strategy_stats[strategy]
                    stats['avg_red_hits'] = stats['total_red_hits'] / stats['count']
                    stats['avg_blue_hits'] = stats['total_blue_hits'] / stats['count']
                    stats['avg_score'] = stats['total_score'] / stats['count']
                
                overall_stats['avg_red_hits'] = total_red_hits / len(records)
                overall_stats['avg_blue_hits'] = total_blue_hits / len(records)
                overall_stats['avg_total_score'] = total_scores / len(records)
                overall_stats['red_hit_distribution'] = red_hit_count
                overall_stats['blue_hit_rate'] = blue_hit_count / len(records)
                
                return {
                    'overall': overall_stats,
                    'by_strategy': strategy_stats,
                    'analysis_period': recent_periods
                }
                
        except Exception as e:
            print(f"获取预测准确率统计失败: {e}")
            return {}
    
    def export_data_to_csv(self) -> bool:
        """导出数据到CSV文件"""
        try:
            # 导出开奖结果
            with sqlite3.connect(self.db_path) as conn:
                df_results = pd.read_sql_query('''
                    SELECT issue_number, draw_date, 
                           red_ball_1, red_ball_2, red_ball_3, red_ball_4, red_ball_5, red_ball_6,
                           blue_ball, total_sales, pool_amount
                    FROM lottery_results 
                    ORDER BY draw_date DESC
                ''', conn)
                
                results_csv = os.path.join(self.data_dir, "lottery_results_export.csv")
                df_results.to_csv(results_csv, index=False, encoding='utf-8-sig')
            
            # 导出预测记录
            with sqlite3.connect(self.predictions_db) as conn:
                df_predictions = pd.read_sql_query('''
                    SELECT issue_number, prediction_date, strategy_name,
                           predicted_red_1, predicted_red_2, predicted_red_3, 
                           predicted_red_4, predicted_red_5, predicted_red_6, predicted_blue,
                           actual_red_1, actual_red_2, actual_red_3,
                           actual_red_4, actual_red_5, actual_red_6, actual_blue,
                           red_hits, blue_hit, total_score
                    FROM prediction_records 
                    ORDER BY prediction_date DESC
                ''', conn)
                
                predictions_csv = os.path.join(self.data_dir, "prediction_records_export.csv")
                df_predictions.to_csv(predictions_csv, index=False, encoding='utf-8-sig')
            
            print(f"✓ 数据已导出到CSV文件")
            print(f"   开奖结果: {results_csv}")
            print(f"   预测记录: {predictions_csv}")
            return True
            
        except Exception as e:
            print(f"❌ 导出数据失败: {e}")
            return False
    
    def batch_add_lottery_results(self, results_data: List[Dict]) -> int:
        """批量添加开奖结果"""
        success_count = 0
        
        for result in results_data:
            if self.add_lottery_result(
                issue_number=result['issue_number'],
                draw_date=result['draw_date'],
                red_balls=result['red_balls'],
                blue_ball=result['blue_ball'],
                total_sales=result.get('total_sales', 0),
                pool_amount=result.get('pool_amount', 0),
                first_prize_count=result.get('first_prize_count', 0),
                first_prize_amount=result.get('first_prize_amount', 0)
            ):
                success_count += 1
        
        print(f"✓ 批量添加完成: {success_count}/{len(results_data)} 条记录成功")
        return success_count
    
    def get_recent_results(self, count: int = 10) -> List[Dict]:
        """获取最近N期开奖结果"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT issue_number, draw_date, 
                           red_ball_1, red_ball_2, red_ball_3, red_ball_4, red_ball_5, red_ball_6,
                           blue_ball
                    FROM lottery_results 
                    ORDER BY draw_date DESC 
                    LIMIT ?
                ''', (count,))
                
                results = []
                for row in cursor.fetchall():
                    results.append({
                        'issue_number': row[0],
                        'draw_date': row[1],
                        'red_balls': [row[2], row[3], row[4], row[5], row[6], row[7]],
                        'blue_ball': row[8]
                    })
                
                return results
                
        except Exception as e:
            print(f"获取最近开奖结果失败: {e}")
            return []
    
    def calculate_number_frequency(self, recent_periods: int = 100) -> Dict:
        """计算号码出现频率"""
        try:
            recent_results = self.get_recent_results(recent_periods)
            
            red_freq = {}
            blue_freq = {}
            
            for result in recent_results:
                # 统计红球频率
                for red_ball in result['red_balls']:
                    red_freq[red_ball] = red_freq.get(red_ball, 0) + 1
                
                # 统计蓝球频率
                blue_ball = result['blue_ball']
                blue_freq[blue_ball] = blue_freq.get(blue_ball, 0) + 1
            
            return {
                'red_frequency': red_freq,
                'blue_frequency': blue_freq,
                'analysis_periods': len(recent_results)
            }
            
        except Exception as e:
            print(f"计算号码频率失败: {e}")
            return {}

# 示例使用
if __name__ == "__main__":
    # 创建数据管理器实例
    data_manager = LotteryDataManager()
    
    # 添加一些示例开奖数据
    sample_results = [
        {
            'issue_number': '2024001',
            'draw_date': '2024-01-02',
            'red_balls': [3, 7, 12, 18, 25, 32],
            'blue_ball': 8,
            'total_sales': 350000000,
            'pool_amount': 800000000
        },
        {
            'issue_number': '2024002',
            'draw_date': '2024-01-04',
            'red_balls': [1, 9, 15, 21, 28, 33],
            'blue_ball': 12,
            'total_sales': 360000000,
            'pool_amount': 820000000
        }
    ]
    
    # 批量添加开奖结果
    data_manager.batch_add_lottery_results(sample_results)
    
    # 添加预测记录
    data_manager.add_prediction_record(
        issue_number='2024003',
        strategy_name='六维融合核心策略',
        predicted_red=[5, 11, 16, 22, 27, 30],
        predicted_blue=6,
        weights_used={'red_weights': {'miss_data': 0.25}, 'blue_weights': {'miss_data': 0.50}}
    )
    
    # 获取统计信息
    stats = data_manager.get_prediction_accuracy_stats()
    print("\n预测准确率统计:")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    
    # 导出数据
    data_manager.export_data_to_csv()