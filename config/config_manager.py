#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
配置管理模块
管理双色球预测系统与大模型集成的配置设置
"""

import json
import os
from typing import Dict, Any


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_dir: str = "config"):
        """
        初始化配置管理器
        
        Args:
            config_dir: 配置文件目录
        """
        self.config_dir = config_dir
        self.config = {}
        self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        config_files = [
            "llm_config.json"
        ]
        
        for config_file in config_files:
            file_path = os.path.join(self.config_dir, config_file)
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        config_data = json.load(f)
                        # 合并配置
                        self.config.update(config_data)
                except Exception as e:
                    print(f"加载配置文件失败 {file_path}: {e}")
            else:
                print(f"配置文件不存在: {file_path}")
    
    def get_llm_settings(self) -> Dict[str, Any]:
        """
        获取大模型设置
        
        Returns:
            Dict: 大模型设置
        """
        return self.config.get("llm_settings", {})
    
    def get_default_model(self) -> str:
        """
        获取默认模型名称
        
        Returns:
            str: 默认模型名称
        """
        llm_settings = self.get_llm_settings()
        return llm_settings.get("default_model", "llama3")
    
    def get_system_prompt(self, prompt_type: str) -> str:
        """
        获取系统提示
        
        Args:
            prompt_type: 提示类型
            
        Returns:
            str: 系统提示
        """
        system_prompts = self.config.get("system_prompts", {})
        return system_prompts.get(prompt_type, "")
    
    def get_analysis_prompt(self, prompt_type: str) -> str:
        """
        获取分析提示
        
        Args:
            prompt_type: 提示类型
            
        Returns:
            str: 分析提示
        """
        analysis_prompts = self.config.get("analysis_prompts", {})
        return analysis_prompts.get(prompt_type, "")
    
    def get_review_settings(self) -> Dict[str, Any]:
        """
        获取复盘设置
        
        Returns:
            Dict: 复盘设置
        """
        return self.config.get("review_settings", {})
    
    def update_config(self, key: str, value: Any):
        """
        更新配置
        
        Args:
            key: 配置键
            value: 配置值
        """
        self.config[key] = value
        self.save_config()
    
    def save_config(self):
        """保存配置到文件"""
        # 这里可以实现配置持久化
        pass


def main():
    """主函数 - 演示配置管理器使用"""
    print("配置管理器演示")
    print("=" * 20)
    
    # 创建配置管理器
    config_manager = ConfigManager()
    
    # 显示配置信息
    print("大模型设置:")
    llm_settings = config_manager.get_llm_settings()
    for key, value in llm_settings.items():
        print(f"  {key}: {value}")
    
    print("\n系统提示:")
    system_prompt = config_manager.get_system_prompt("data_analyst")
    print(f"  数据分析师提示: {system_prompt[:50]}...")
    
    print("\n复盘设置:")
    review_settings = config_manager.get_review_settings()
    for key, value in review_settings.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()