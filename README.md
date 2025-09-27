# 🎯 双色球智能预测系统 (Deep Learning Lottery Prediction System)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/TensorFlow-2.20.0-orange.svg" alt="TensorFlow">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-1.0.0-red.svg" alt="Version">
</p>

## 📖 项目简介

基于深度学习和多维度融合分析的双色球智能预测系统，集成了**复盘优化机制**和**个性化种子号码支持**。系统采用TensorFlow LSTM神经网络，结合六大分析维度，通过智能权重优化算法持续提升预测准确率。

## ✨ 核心特性

### 🧠 深度学习预测引擎
- **三层LSTM神经网络**：128→96→64神经元架构
- **TensorFlow 2.20.0**：最新深度学习框架
- **时序模式学习**：智能识别历史开奖规律

### 📊 六维度融合分析
- **遗漏数据分析** (25%)：基于号码出现频率的智能分析
- **五行分析** (20%)：传统五行理论与现代统计结合
- **大小走势** (20%)：号码大小分布趋势预测
- **奇偶走势** (20%)：奇偶数比例平衡分析
- **深度学习** (15%)：LSTM神经网络预测结果
- **蓝球分布** (30%)：专门的蓝球预测算法

### 🔄 智能复盘优化系统
- **自动复盘分析**：每期开奖后自动分析预测效果
- **权重动态调整**：基于预测准确率优化各维度权重
- **三种优化算法**：网格搜索、贝叶斯优化、遗传算法
- **可视化分析**：Streamlit界面展示优化过程

### 🎯 个性化预测
- **种子号码支持**：用户可输入偏好号码
- **权重个性化调整**：根据种子号码动态调整预测权重
- **多组合生成**：一次生成10组高质量预测组合

## 🏗️ 系统架构

```
lottery_prediction/
├── 📁 核心预测模块
│   ├── miss_enhanced_predictor.py      # 主预测器（集成复盘优化）
│   ├── enhanced_deep_learning_predictor.py  # 深度学习预测器
│   ├── deep_learning_predictor.py      # 基础深度学习模型
│   └── deep_learning_10_combinations.py # 多组合生成器
├── 📁 复盘优化系统
│   ├── backtest_optimizer.py           # 复盘优化核心
│   ├── weight_optimizer.py             # 智能权重优化器
│   ├── backtest_report_generator.py    # 复盘报告生成器
│   └── backtest_dashboard.py           # 可视化分析界面
├── 📁 数据管理
│   ├── lottery_data_manager.py         # 数据库管理器
│   └── data/                          # SQLite数据库
├── 📁 工具模块
│   ├── utils/                         # 工具函数集合
│   └── config/                        # 配置文件
├── 📁 示例和文档
│   ├── examples/                      # 使用示例
│   ├── USAGE.md                       # 详细使用说明
│   └── BACKTEST_README.md             # 复盘系统说明
└── 📁 模型存储
    └── models/                        # 训练模型保存
```

## 🚀 快速开始

### 环境要求

```bash
Python >= 3.8
TensorFlow >= 2.20.0
SQLite3
Streamlit >= 1.0
```

### 安装依赖

```bash
pip install -r requirements.txt
```

### 基础预测

```bash
# 运行基础预浌
python miss_enhanced_predictor.py

# 生成10组预测组合
python deep_learning_10_combinations.py

# 个性化预测（包含种子号码）
python predict_next_issue.py
```

### 复盘优化系统

```bash
# 运行复盘优化演示
python simple_demo.py

# 启动可视化分析界面
streamlit run backtest_dashboard.py

# 更新开奖结果和复盘分析
python update_result_25111.py
```

## 📊 使用示例

### 基础预测使用

```python
from miss_enhanced_predictor import MissDataEnhancedPredictor

# 创建预测器实例
predictor = MissDataEnhancedPredictor()

# 运行预测
results = predictor.predict_next_issue()

# 输出结果
predictor.format_prediction_results(results)
```

### 个性化预测使用

```python
from miss_enhanced_predictor import MissDataEnhancedPredictor

# 种子号码设置
seed_numbers = {
    'red_seeds': [7, 12, 20, 25],  # 红球种子号码
    'blue_seeds': [5, 11]          # 蓝球种子号码
}

# 创建预测器
predictor = MissDataEnhancedPredictor()

# 个性化预测
results = predictor.predict_with_seeds(seed_numbers)

# 生成10组高质量组合
combinations = predictor.generate_multiple_combinations(10, seed_numbers)
```

### 复盘优化使用

```python
from backtest_optimizer import BacktestOptimizer
from weight_optimizer import IntelligentWeightOptimizer

# 初始化复盘优化系统
backtest_optimizer = BacktestOptimizer()
weight_optimizer = IntelligentWeightOptimizer()

# 记录预测结果
backtest_optimizer.record_prediction_result(
    issue_number="25111",
    predicted_red=[9, 14, 18, 28, 31, 33],
    predicted_blue=12,
    prediction_date="2024-09-25"
)

# 更新实际开奖结果
backtest_optimizer.update_actual_result(
    issue_number="25111",
    actual_red=[9, 14, 18, 28, 31, 33],
    actual_blue=12
)

# 执行权重优化
optimization_result = backtest_optimizer.optimize_weights(auto_apply=True)
print(f"优化结果: {optimization_result}")
```


## 📋 预测结果示例

```
==================== 双色球第25112期预测 ====================

🔎 深度学习分析结果:
  红球预测: [02, 08, 15, 21, 28, 33] (置信度: 85.2%)
  蓝球预测: 11 (置信度: 78.9%)

📊 六维度融合分析:
  • 遗漏数据分析 (25%): 热码区间集中在 15-25
  • 五行分析 (20%): 金水组合趋势强劲
  • 大小走势 (20%): 大号优势，比例 4:2
  • 奇偶走势 (20%): 奇偶平衡，比例 3:3
  • 蓝球分布 (30%): 中区间蓝球热点频繁

🎯 个性化推荐 (基于种子号码: [7,12,20,25]):
  组合 1: 07 12 20 25 28 33 + 11 [高置信度]
  组合 2: 02 08 15 21 28 33 + 05 [深度学习优化]
  组合 3: 09 14 18 25 31 33 + 11 [融合分析结果]

📈 预测置信度: 82.5%
🔄 最近优化: 红球遗漏数据权重 +5%, 蓝球分布权重 +3%
```

## 📊 复盘优化系统

### 核心特性

- **自动统计分析**：自动计算预测准确率和各维度贡献度
- **智能权重优化**：使用机器学习算法优化权重配置
- **可视化分析**：Streamlit交互式报告和趋势分析
- **多算法支持**：网格搜索、贝叶斯优化、遗传算法

### 优化算法对比

| 算法 | 优点 | 适用场景 |
|------|------|----------|
| 网格搜索 | 全局最优、稳定 | 小规模参数空间 |
| 贝叶斯优化 | 高效、智能 | 大规模连续参数空间 |
| 遗传算法 | 全局搜索、鲁棒 | 复杂非线性优化问题 |

## 📄 文档目录

- [📚 详细使用说明](USAGE.md)
- [🔄 复盘优化系统文档](BACKTEST_README.md)
- [📁 API文档](docs/API.md) (待完成)
- [📈 性能评估报告](docs/PERFORMANCE.md) (待完成)

## 📦 发布版本

### v1.0.0 (2024-09-27)

**新增特性:**
- ✨ 完整的复盘优化系统
- 🎯 个性化种子号码支持
- 🧠 三层LSTM深度学习模型
- 📊 六维度融合分析算法
- 🔄 智能权重优化算法
- 📋 Streamlit可视化分析界面

**技术改进:**
- ⚙️ SQLite数据库存储优化
- 🛠️ 模块化架构设计
- 📊 性能监控和日志系统

## 🕰️ 最新更新记录

**2024-09-27:**
- ✅ 第25111期开奖结果已更新：09 14 18 28 31 33 + 12
- 🔄 完成复盘分析，权重优化结果应用
- 🎯 生成第25112期个性化预测（支持种子号码）
- 📋 新增10组多组合生成功能

## ⚠️ 风险提示

**重要声明**：

🚨 **仅供学习研究使用**：本项目基于数学模型和统计学分析，不保证任何投资收益。

💰 **理性投资**：彩票投资存在风险，请理性参与，勿过度投入。

🔬 **科学态度**：系统采用科学的数学模型，但彩票本质上仍具有随机性。

## 📜 许可证

```
MIT License

Copyright (c) 2024 双色球智能预测系统

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 贡献和支持

感谢您对本项目的关注！如果您发现了问题或有改进建议，欢迎提交 Issue 或 Pull Request。

### 联系方式

- 📧 Email: lottery.ai.prediction@gmail.com
- 💬 问题反馈: [GitHub Issues](https://github.com/your-username/lottery-prediction/issues)
- 📝 功能建议: [GitHub Discussions](https://github.com/your-username/lottery-prediction/discussions)

---

<p align="center">
  ⭐ 如果本项目对您有帮助，请给我们一个 Star ⭐
</p>

<p align="center">
  Made with ❤️ by 双色球智能预测系统开发团队
</p>