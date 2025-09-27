#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双色球智能预测系统安装配置
Setup configuration for Lottery Prediction System
"""

from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    try:
        with open("README.md", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "双色球智能预测系统 - 基于深度学习和多维度融合分析的彩票预测系统"

# 读取requirements.txt
def read_requirements():
    try:
        with open("requirements.txt", "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip() and not line.startswith("#")]
    except FileNotFoundError:
        return []

setup(
    name="lottery-prediction-system",
    version="1.0.0",
    author="双色球智能预测系统开发团队",
    author_email="lottery.ai.prediction@gmail.com",
    description="基于深度学习和多维度融合分析的双色球智能预测系统",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/lottery-prediction",
    project_urls={
        "Bug Reports": "https://github.com/your-username/lottery-prediction/issues",
        "Source": "https://github.com/your-username/lottery-prediction",
        "Documentation": "https://github.com/your-username/lottery-prediction/blob/main/README.md",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
            "pytest-cov>=3.0.0",
        ],
        "viz": [
            "plotly>=5.0.0",
            "bokeh>=2.4.0",
            "dash>=2.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "lottery-predict=miss_enhanced_predictor:main",
            "lottery-backtest=simple_demo:main",
            "lottery-dashboard=backtest_dashboard:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.csv", "*.md", "*.txt"],
        "data": ["*.json", "*.csv"],
        "config": ["*.json"],
        "models": ["*.py"],
    },
    keywords=[
        "lottery", "prediction", "deep-learning", "tensorflow", 
        "machine-learning", "data-analysis", "ai", "neural-network",
        "双色球", "预测", "深度学习", "人工智能"
    ],
    zip_safe=False,
    platforms=["any"],
    license="MIT",
)