#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
本地大模型集成模块
将双色球预测系统与本地大模型结合，实现智能分析和优化
"""

import json
import os
import subprocess
from typing import List, Dict, Any, Optional
from datetime import datetime


class LLMIntegrator:
    """本地大模型集成器"""
    
    def __init__(self, model_name: str = "llama3"):
        """
        初始化集成器
        
        Args:
            model_name: 本地大模型名称
        """
        self.model_name = model_name
        self.prediction_results = None
        self.analysis_history = []
        
    def check_ollama_status(self) -> bool:
        """
        检查Ollama服务状态
        
        Returns:
            bool: Ollama是否可用
        """
        try:
            result = subprocess.run(
                ["ollama", "list"], 
                capture_output=True, 
                text=True, 
                timeout=10
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def send_to_llm(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        发送请求到本地大模型
        
        Args:
            prompt: 用户提示
            system_prompt: 系统提示（可选）
            
        Returns:
            str: 模型响应
        """
        try:
            # 构建对话历史
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            # 使用curl调用Ollama API
            import requests
            
            url = "http://localhost:11434/api/chat"
            payload = {
                "model": self.model_name,
                "messages": messages,
                "stream": False
            }
            
            response = requests.post(url, json=payload, timeout=60)
            if response.status_code == 200:
                result = response.json()
                return result["message"]["content"]
            else:
                return f"模型调用失败: {response.status_code}"
                
        except Exception as e:
            return f"模型调用异常: {str(e)}"
    
    def analyze_with_llm(self, prediction_data: Dict) -> Dict:
        """
        使用大模型分析预测结果
        
        Args:
            prediction_data: 预测数据
            
        Returns:
            Dict: 分析结果
        """
        # 构建分析提示
        prompt = f"""
        请分析以下双色球预测数据，并提供专业建议：

        预测结果：
        宏观趋势诊断: {prediction_data.get('macro_trend', '未知')}
        微观趋势诊断: {prediction_data.get('micro_trend', '未知')}
        
        推荐号码：
        {self._format_recommendations(prediction_data.get('recommendations', []))}
        
        号码池分析：
        红球冷号池: {prediction_data.get('cold_pool', {}).get('red', [])}
        红球温号池: {prediction_data.get('warm_pool', {}).get('red', [])}
        红球热号池: {prediction_data.get('hot_pool', {}).get('red', [])}
        
        请从以下角度进行分析：
        1. 当前趋势的合理性评估
        2. 推荐号码的潜在风险
        3. 号码池分布的优化建议
        4. 其他补充建议
        """
        
        system_prompt = """
        你是一位专业的彩票数据分析专家，擅长双色球号码分析和预测。
        请基于统计学原理和历史数据分析，提供客观、专业的建议。
        避免任何形式的"必中"承诺，强调概率和风险控制。
        """
        
        llm_analysis = self.send_to_llm(prompt, system_prompt)
        
        return {
            "llm_analysis": llm_analysis,
            "analysis_time": datetime.now().isoformat(),
            "model_used": self.model_name
        }
    
    def _format_recommendations(self, recommendations: List[Dict]) -> str:
        """
        格式化推荐号码
        
        Args:
            recommendations: 推荐号码列表
            
        Returns:
            str: 格式化字符串
        """
        formatted = []
        for i, rec in enumerate(recommendations, 1):
            red_str = ' '.join([f"{n:02d}" for n in rec['red']])
            formatted.append(f"组合 {i}: {red_str} + {rec['blue']:02d}")
        return '\n'.join(formatted)
    
    def post_draw_analysis(self, draw_result: Dict, prediction_data: Dict) -> Dict:
        """
        开奖后复盘分析
        
        Args:
            draw_result: 实际开奖结果
            prediction_data: 预测数据
            
        Returns:
            Dict: 复盘分析结果
        """
        # 构建复盘提示
        prompt = f"""
        请对以下双色球预测进行复盘分析：

        实际开奖结果：
        期号: {draw_result.get('issue', '未知')}
        开奖日期: {draw_result.get('date', '未知')}
        红球: {' '.join([f"{n:02d}" for n in draw_result.get('red', [])])}
        蓝球: {draw_result.get('blue', '未知'):02d}
        
        预测数据：
        宏观趋势诊断: {prediction_data.get('macro_trend', '未知')}
        微观趋势诊断: {prediction_data.get('micro_trend', '未知')}
        推荐号码:
        {self._format_recommendations(prediction_data.get('recommendations', []))}
        
        请从以下角度进行复盘：
        1. 趋势判断准确性评估
        2. 推荐号码与实际结果的匹配度分析
        3. 模型表现总结
        4. 改进建议
        """
        
        system_prompt = """
        你是一位专业的数据分析专家，擅长模型评估和优化。
        请基于实际结果与预测的对比，提供客观的复盘分析。
        重点关注模型的准确性和改进方向。
        """
        
        post_draw_analysis = self.send_to_llm(prompt, system_prompt)
        
        # 保存复盘记录
        review_record = {
            "draw_result": draw_result,
            "prediction_data": prediction_data,
            "post_draw_analysis": post_draw_analysis,
            "review_time": datetime.now().isoformat()
        }
        
        self.analysis_history.append(review_record)
        
        return {
            "post_draw_analysis": post_draw_analysis,
            "review_record": review_record
        }
    
    def optimize_strategy(self, review_results: List[Dict]) -> str:
        """
        基于复盘结果优化策略
        
        Args:
            review_results: 复盘结果列表
            
        Returns:
            str: 优化建议
        """
        # 构建优化提示
        prompt = f"""
        基于以下{len(review_results)}期的复盘分析结果，请提供策略优化建议：

        复盘摘要：
        {self._format_review_summary(review_results)}
        
        请从以下角度提供优化建议：
        1. 趋势判断算法改进
        2. 号码池构建优化
        3. 权重分配策略调整
        4. 新特征引入建议
        5. 整体策略迭代方向
        """
        
        system_prompt = """
        你是一位专业的机器学习专家，擅长模型优化和策略迭代。
        请基于历史复盘数据，提供具体可行的优化建议。
        重点关注如何提升预测准确性和稳定性。
        """
        
        optimization_suggestion = self.send_to_llm(prompt, system_prompt)
        
        return optimization_suggestion
    
    def _format_review_summary(self, review_results: List[Dict]) -> str:
        """
        格式化复盘摘要
        
        Args:
            review_results: 复盘结果列表
            
        Returns:
            str: 格式化摘要
        """
        summary = []
        for i, result in enumerate(review_results[-5:], 1):  # 只显示最近5期
            draw = result.get("draw_result", {})
            summary.append(f"第{i}期: {draw.get('issue', '未知')}期 - {draw.get('date', '未知')}")
        return '\n'.join(summary)
    
    def interactive_analysis(self, user_question: str, context_data: Optional[Dict] = None) -> str:
        """
        交互式分析
        
        Args:
            user_question: 用户问题
            context_data: 上下文数据（可选）
            
        Returns:
            str: 分析结果
        """
        # 构建上下文提示
        context_prompt = ""
        if context_data:
            context_prompt = f"""
            相关上下文数据：
            {json.dumps(context_data, ensure_ascii=False, indent=2)}
            """
        
        prompt = f"""
        用户问题：{user_question}
        {context_prompt}
        
        请基于双色球分析专业知识回答用户问题。
        """
        
        system_prompt = """
        你是一位专业的双色球数据分析专家，能够回答各种相关问题。
        请提供准确、有用的信息，避免不切实际的承诺。
        """
        
        return self.send_to_llm(prompt, system_prompt)


def main():
    """主函数 - 演示集成器使用"""
    print("双色球智能分析系统 - 本地大模型集成演示")
    print("=" * 40)
    
    # 创建集成器实例
    integrator = LLMIntegrator("llama3")
    
    # 检查Ollama状态
    if not integrator.check_ollama_status():
        print("警告: Ollama服务不可用，部分功能将受限")
        return
    
    # 模拟预测数据
    sample_prediction = {
        "macro_trend": "热码强延续期",
        "micro_trend": "近期连号表现活跃；重号概率走高；6尾数同尾号趋势强劲",
        "cold_pool": {"red": [], "blue": []},
        "warm_pool": {"red": [1, 2, 6, 7, 8, 9, 10, 14, 15, 17, 18, 19, 20, 22, 26, 27, 32], 
                     "blue": [1, 4, 6, 7, 12, 14, 15, 16]},
        "hot_pool": {"red": [3, 4, 5, 11, 12, 13, 16, 21, 23, 24, 25, 28, 29, 30, 31, 33], 
                    "blue": [2, 3, 5, 8, 9, 10, 11, 13]},
        "recommendations": [
            {"red": [2, 4, 20, 21, 26, 30], "blue": 12, "strategy": "[1冷+2温+3热] 连号趋势强化 重号概率偏高"},
            {"red": [8, 15, 16, 20, 25, 28], "blue": 14, "strategy": "[1冷+2温+3热] 连号趋势强化 重号概率偏高"}
        ]
    }
    
    # 使用大模型分析预测结果
    print("正在使用大模型分析预测结果...")
    llm_result = integrator.analyze_with_llm(sample_prediction)
    print("大模型分析结果:")
    print(llm_result["llm_analysis"])
    
    # 模拟开奖后复盘
    print("\n模拟开奖后复盘分析...")
    draw_result = {
        "issue": 2025109,
        "date": "2025-09-21(日)",
        "red": [5, 6, 9, 17, 18, 31],
        "blue": 3
    }
    
    post_draw_result = integrator.post_draw_analysis(draw_result, sample_prediction)
    print("复盘分析结果:")
    print(post_draw_result["post_draw_analysis"])


if __name__ == "__main__":
    main()