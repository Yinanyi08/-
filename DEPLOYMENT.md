# 🚀 部署指南 (Deployment Guide)

本文档提供了双色球智能预测系统的完整部署指南，包括本地部署、服务器部署和容器化部署等多种方式。

## 📋 目录
- [环境准备](#环境准备)
- [本地部署](#本地部署)
- [服务器部署](#服务器部署)
- [Docker容器化部署](#docker容器化部署)
- [Streamlit云部署](#streamlit云部署)
- [常见问题](#常见问题)

## 🔧 环境准备

### 系统要求
- **操作系统**: Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **Python版本**: 3.8 - 3.11
- **内存**: 建议 4GB+
- **存储空间**: 2GB+
- **网络**: 稳定的互联网连接（用于安装依赖）

### 必要软件
```bash
# Python 3.8+
python --version

# Git (可选，用于克隆项目)
git --version

# pip (Python包管理器)
pip --version
```

## 💻 本地部署

### 1. 获取项目代码

#### 方式一：Git克隆
```bash
git clone https://github.com/your-username/lottery-prediction.git
cd lottery-prediction
```

#### 方式二：下载ZIP
1. 访问GitHub项目页面
2. 点击 "Code" → "Download ZIP"
3. 解压到本地目录

### 2. 创建虚拟环境（推荐）
```bash
# 创建虚拟环境
python -m venv lottery_env

# 激活虚拟环境
# Windows:
lottery_env\Scripts\activate
# macOS/Linux:
source lottery_env/bin/activate
```

### 3. 安装依赖包
```bash
# 升级pip
python -m pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt

# 验证安装
python -c "import tensorflow; print(f'TensorFlow: {tensorflow.__version__}')"
```

### 4. 运行系统
```bash
# 基础预测
python miss_enhanced_predictor.py

# 可视化界面
streamlit run backtest_dashboard.py

# 复盘优化演示
python simple_demo.py
```

### 5. 验证安装
```bash
# 运行测试
python -m pytest tests/

# 检查数据完整性
python utils/check_data_integrity.py
```

## 🌐 服务器部署

### 1. 服务器准备
```bash
# 更新系统包
sudo apt update && sudo apt upgrade -y

# 安装Python和相关工具
sudo apt install python3 python3-pip python3-venv git -y

# 安装系统级依赖
sudo apt install build-essential libssl-dev libffi-dev python3-dev -y
```

### 2. 项目部署
```bash
# 创建项目目录
sudo mkdir -p /opt/lottery-prediction
sudo chown $USER:$USER /opt/lottery-prediction
cd /opt/lottery-prediction

# 克隆项目
git clone https://github.com/your-username/lottery-prediction.git .

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置服务（systemd）
创建服务文件：
```bash
sudo nano /etc/systemd/system/lottery-prediction.service
```

内容：
```ini
[Unit]
Description=Lottery Prediction System
After=network.target

[Service]
Type=simple
User=lottery
WorkingDirectory=/opt/lottery-prediction
Environment=PATH=/opt/lottery-prediction/venv/bin
ExecStart=/opt/lottery-prediction/venv/bin/streamlit run backtest_dashboard.py --server.port=8501 --server.address=0.0.0.0
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

启动服务：
```bash
# 创建用户
sudo useradd -r -s /bin/false lottery
sudo chown -R lottery:lottery /opt/lottery-prediction

# 启动服务
sudo systemctl daemon-reload
sudo systemctl enable lottery-prediction
sudo systemctl start lottery-prediction

# 检查状态
sudo systemctl status lottery-prediction
```

### 4. 配置反向代理（Nginx）
```bash
# 安装Nginx
sudo apt install nginx -y

# 创建配置文件
sudo nano /etc/nginx/sites-available/lottery-prediction
```

Nginx配置：
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }
}
```

启用配置：
```bash
sudo ln -s /etc/nginx/sites-available/lottery-prediction /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## 🐳 Docker容器化部署

### 1. 创建Dockerfile
```dockerfile
FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    && rm -rf /var/lib/apt/lists/*

# 复制文件
COPY requirements.txt .
COPY . .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 暴露端口
EXPOSE 8501

# 健康检查
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# 启动命令
CMD ["streamlit", "run", "backtest_dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 2. 创建docker-compose.yml
```yaml
version: '3.8'

services:
  lottery-prediction:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./logs:/app/logs
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - lottery-prediction
    restart: unless-stopped
```

### 3. 部署命令
```bash
# 构建和启动
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down

# 更新部署
docker-compose pull && docker-compose up -d
```

## ☁️ Streamlit云部署

### 1. 准备项目
1. 确保代码已推送到GitHub
2. 创建 `.streamlit/config.toml` 文件：
```toml
[server]
port = 8501
address = "0.0.0.0"

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### 2. 部署到Streamlit Cloud
1. 访问 [share.streamlit.io](https://share.streamlit.io)
2. 登录GitHub账户
3. 选择项目仓库
4. 设置主文件为 `backtest_dashboard.py`
5. 点击Deploy

### 3. 环境变量配置
在Streamlit Cloud中设置必要的环境变量：
```
PYTHONPATH=/app
TF_CPP_MIN_LOG_LEVEL=2
```

## 🔧 生产环境配置

### 1. 性能优化
```python
# config/production.py
import os

# TensorFlow配置
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['CUDA_VISIBLE_DEVICES'] = '0'  # 如果有GPU

# 内存管理
import tensorflow as tf
gpus = tf.config.experimental.list_physical_devices('GPU')
if gpus:
    tf.config.experimental.set_memory_growth(gpus[0], True)
```

### 2. 监控和日志
```python
# 配置日志
import logging
from loguru import logger

# 设置日志级别
logging.basicConfig(level=logging.INFO)

# 添加文件日志
logger.add("logs/prediction_{time}.log", rotation="1 day", retention="30 days")
```

### 3. 安全配置
```bash
# 防火墙配置
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable

# SSL证书（Let's Encrypt）
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

## ❓ 常见问题

### Q1: TensorFlow安装失败
```bash
# 解决方案1：使用conda
conda install tensorflow

# 解决方案2：指定版本
pip install tensorflow==2.15.0

# 解决方案3：CPU版本
pip install tensorflow-cpu
```

### Q2: Streamlit启动失败
```bash
# 检查端口占用
netstat -tlnp | grep 8501

# 指定其他端口
streamlit run backtest_dashboard.py --server.port=8502
```

### Q3: 内存不足错误
```python
# 减少批处理大小
batch_size = 32  # 默认值降低

# 清理内存
import gc
gc.collect()
```

### Q4: 权限问题
```bash
# 修复文件权限
chmod +x *.py
chown -R $USER:$USER .
```

### Q5: 数据库锁定错误
```python
# SQLite并发配置
import sqlite3
conn = sqlite3.connect('data/lottery.db', timeout=20)
```

## 📞 技术支持

如果在部署过程中遇到问题：

1. 📚 查看 [常见问题文档](docs/FAQ.md)
2. 🐛 提交 [Issue](https://github.com/your-username/lottery-prediction/issues)
3. 💬 参与 [讨论](https://github.com/your-username/lottery-prediction/discussions)
4. 📧 联系邮箱：lottery.ai.prediction@gmail.com

---
祝您部署顺利！🎉