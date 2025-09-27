# 双色球智能预测系统使用说明

## 系统概述

本系统是一个基于双重动态分析模型的双色球彩票智能预测系统，采用宏观趋势诊断与微观结构分析相结合的方法，为用户提供逻辑严密、层次清晰、高度定制化的号码推荐策略。

## 系统架构

```
lottery_prediction/
├── README.md                    # 项目说明
├── USAGE.md                     # 使用说明（当前文件）
├── requirements.txt             # 依赖包列表
├── lottery_predictor.py        # 核心预测器
├── data/                       # 数据目录
│   ├── historical_data.json    # 历史开奖数据示例
│   └── visualizations/         # 可视化图形输出目录
├── models/                     # 模型模块
│   ├── macro_trend_analyzer.py # 宏观趋势分析器
│   ├── micro_structure_analyzer.py # 微观结构分析器
│   └── weighting_engine.py     # 动态加权引擎
├── utils/                      # 工具模块
│   ├── data_processor.py       # 数据处理器
│   └── visualization.py        # 数据可视化工具
└── examples/                   # 使用示例
    ├── sample_usage.py         # 基本使用示例
    └── complete_workflow.py    # 完整工作流程示例
```

## 安装与配置

### 1. 环境要求

- Python 3.7 或更高版本
- pip 包管理器

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 验证安装

```bash
python -c "import numpy, matplotlib; print('依赖包安装成功')"
```

## 快速开始

### 基本使用

```python
from lottery_prediction.lottery_predictor import LotteryPredictor

# 创建预测器实例
predictor = LotteryPredictor()

# 运行预测（使用模拟数据）
results = predictor.run_prediction()

# 打印结果
predictor.print_results(results)
```

### 定制化预测

```python
from lottery_prediction.lottery_predictor import LotteryPredictor

# 用户提供的种子号码
seed_numbers = [5, 12, 23]  # 用户认为可能出的号码

# 创建预测器实例
predictor = LotteryPredictor()

# 运行预测
results = predictor.run_prediction(seed_numbers)

# 打印结果
predictor.print_results(results)
```

## 数据准备

### 数据格式

系统支持两种数据格式：

1. JSON格式（推荐）：
```json
[
  {
    "issue": 2025001,
    "date": "2025-01-01",
    "red": [1, 5, 12, 18, 25, 30],
    "blue": 8
  }
]
```

2. CSV格式：
```csv
issue,date,red,blue
2025001,2025-01-01,"1,5,12,18,25,30",8
```

### 加载自定义数据

```python
from lottery_prediction.utils.data_processor import DataProcessor

# 加载JSON数据
data = DataProcessor.load_json_data('path/to/your/data.json')

# 加载CSV数据
data = DataProcessor.load_csv_data('path/to/your/data.csv')

# 验证数据格式
if DataProcessor.validate_data(data):
    print("数据格式正确")
```

## 核心功能详解

### 1. 宏观趋势诊断

系统通过分析近期开奖号码在冷、温、热号码池中的分布，判断市场整体趋势：

- **热码强延续期**：热号持续活跃
- **冷码回补期**：冷号开始回补
- **均衡震荡期**：各类号码分布均衡
- **偏热/偏冷震荡期**：某一类号码占优

### 2. 微观结构分析

系统通过滑动窗口算法分析号码间的结构性特征：

- **连号诊断**：分析二连号、三连号活跃度
- **重号诊断**：判断重复号码出现概率
- **同尾号诊断**：运行热尾追踪与冷尾回补双模模块

### 3. 动态加权策略

根据双重诊断结果，系统动态调整选号策略：

- 根据宏观趋势确定冷温热号码组合框架
- 根据微观趋势对特定特征号码加权
- 融合用户种子号码作为最高优先级因子

## 高级使用

### 模块化调用

```python
from lottery_prediction.models.macro_trend_analyzer import MacroTrendAnalyzer
from lottery_prediction.models.micro_structure_analyzer import MicroStructureAnalyzer
from lottery_prediction.models.weighting_engine import WeightingEngine

# 宏观趋势分析
macro_analyzer = MacroTrendAnalyzer()
macro_trend, details = macro_analyzer.diagnose_macro_trend(historical_data)

# 微观结构分析
micro_analyzer = MicroStructureAnalyzer()
micro_trend = micro_analyzer.diagnose_micro_trend(historical_data)

# 动态加权
weighting_engine = WeightingEngine()
result = weighting_engine.dynamic_weighting_process(
    macro_trend, micro_trend, pools, seed_numbers
)
```

### 数据可视化

```python
from lottery_prediction.utils.visualization import LotteryVisualizer

# 创建可视化器
visualizer = LotteryVisualizer()

# 绘制红球频率分布图
fig = visualizer.plot_number_frequency(historical_data, 'red')
visualizer.save_plot(fig, 'red_frequency.png')

# 绘制冷温热分布图
fig = visualizer.plot_cold_warm_hot_distribution(pools)
visualizer.save_plot(fig, 'cold_warm_hot.png')
```

## 系统特点

### 1. 双重动态分析模型
- 宏观层面：动态诊断市场冷、温、热趋势
- 微观层面：敏感捕捉号码间结构性特征

### 2. 智能加权机制
- 根据趋势诊断动态调整号码池权重
- 精细化筛选提升选号精准度
- 个性化种子号码融合

### 3. 完整分析流程
- 数据处理与指标计算
- 冷温热号码池构建
- 双重趋势诊断
- 动态加权与组合生成
- 结果输出与复盘

## 风险提示

**重要声明**：本系统基于概率统计模型进行分析，不保证任何投资收益。彩票投资存在风险，请理性参与。

## 常见问题

### 1. 预测准确率如何？

系统基于历史数据统计分析，无法保证100%准确率。预测结果仅供参考，不能作为投资依据。

### 2. 如何提高预测效果？

- 提供更多历史数据
- 定期更新数据
- 合理使用种子号码
- 结合多期预测结果

### 3. 系统支持哪些数据源？

系统支持标准格式的双色球历史开奖数据，用户可自行获取并转换为系统支持的JSON或CSV格式。

## 技术支持

如有技术问题，请联系项目维护者或在GitHub上提交Issue。