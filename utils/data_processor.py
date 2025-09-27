#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
数据处理工具模块
"""

import json
import csv
from typing import List, Dict, Any


class DataProcessor:
    """数据处理器"""
    
    @staticmethod
    def load_csv_data(file_path: str) -> List[Dict[str, Any]]:
        """
        从CSV文件加载历史开奖数据
        
        Args:
            file_path: CSV文件路径
            
        Returns:
            List[Dict]: 历史开奖数据列表
        """
        data = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # 转换红球号码为整数列表
                    red_balls = [int(x) for x in row['red'].split(',')]
                    # 转换蓝球号码为整数
                    blue_ball = int(row['blue'])
                    
                    data.append({
                        'issue': int(row['issue']),
                        'date': row['date'],
                        'red': red_balls,
                        'blue': blue_ball
                    })
        except Exception as e:
            print(f"加载CSV数据失败: {e}")
            return []
        
        return data
    
    @staticmethod
    def load_json_data(file_path: str) -> List[Dict[str, Any]]:
        """
        从JSON文件加载历史开奖数据
        
        Args:
            file_path: JSON文件路径
            
        Returns:
            List[Dict]: 历史开奖数据列表
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print(f"加载JSON数据失败: {e}")
            return []
    
    @staticmethod
    def save_json_data(data: List[Dict[str, Any]], file_path: str) -> bool:
        """
        将数据保存为JSON文件
        
        Args:
            data: 要保存的数据
            file_path: 保存路径
            
        Returns:
            bool: 是否保存成功
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存JSON数据失败: {e}")
            return False
    
    @staticmethod
    def convert_csv_to_json(csv_file: str, json_file: str) -> bool:
        """
        将CSV格式数据转换为JSON格式
        
        Args:
            csv_file: CSV文件路径
            json_file: JSON文件路径
            
        Returns:
            bool: 是否转换成功
        """
        data = DataProcessor.load_csv_data(csv_file)
        if data:
            return DataProcessor.save_json_data(data, json_file)
        return False
    
    @staticmethod
    def validate_data(data: List[Dict[str, Any]]) -> bool:
        """
        验证数据格式是否正确
        
        Args:
            data: 要验证的数据
            
        Returns:
            bool: 数据是否有效
        """
        if not data:
            print("数据为空")
            return False
        
        for record in data:
            # 检查必要字段
            required_fields = ['issue', 'date', 'red', 'blue']
            for field in required_fields:
                if field not in record:
                    print(f"记录缺少必要字段: {field}")
                    return False
            
            # 检查红球号码
            if not isinstance(record['red'], list) or len(record['red']) != 6:
                print(f"红球号码格式错误: {record['red']}")
                return False
            
            # 检查号码范围
            for ball in record['red']:
                if not isinstance(ball, int) or ball < 1 or ball > 33:
                    print(f"红球号码超出范围: {ball}")
                    return False
            
            # 检查蓝球号码
            if not isinstance(record['blue'], int) or record['blue'] < 1 or record['blue'] > 16:
                print(f"蓝球号码超出范围: {record['blue']}")
                return False
        
        return True


def main():
    """主函数 - 数据处理示例"""
    print("数据处理工具示例")
    
    # 创建示例CSV数据
    sample_data = [
        {
            "issue": 2025001,
            "date": "2025-01-01",
            "red": "1,5,12,18,25,30",
            "blue": "8"
        },
        {
            "issue": 2025002,
            "date": "2025-01-04",
            "red": "3,9,14,21,26,33",
            "blue": "12"
        }
    ]
    
    # 保存为CSV文件
    csv_file = "../data/sample_data.csv"
    try:
        with open(csv_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["issue", "date", "red", "blue"])
            writer.writeheader()
            writer.writerows(sample_data)
        print(f"示例CSV数据已保存到: {csv_file}")
    except Exception as e:
        print(f"保存CSV数据失败: {e}")


if __name__ == "__main__":
    main()