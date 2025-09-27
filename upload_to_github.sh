#!/bin/bash
# 双色球智能预测系统 GitHub 上传脚本
# Lottery Prediction System GitHub Upload Script

echo "🎯 双色球智能预测系统 GitHub 上传脚本"
echo "=============================================="

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 检查是否在git仓库中
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    echo -e "${RED}❌ 错误: 当前目录不是git仓库${NC}"
    exit 1
fi

echo -e "${BLUE}📋 当前项目状态:${NC}"
echo "当前分支: $(git branch --show-current)"
echo "提交数量: $(git rev-list --count HEAD)"
echo "未跟踪文件: $(git ls-files --others --exclude-standard | wc -l)"
echo "已修改文件: $(git diff --name-only | wc -l)"
echo ""

# 检查是否有未提交的更改
if ! git diff-index --quiet HEAD --; then
    echo -e "${YELLOW}⚠️  检测到未提交的更改${NC}"
    echo "已修改的文件:"
    git diff --name-only
    echo ""
    read -p "是否提交这些更改? (y/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git add .
        read -p "请输入提交信息: " commit_message
        git commit -m "$commit_message"
        echo -e "${GREEN}✅ 更改已提交${NC}"
    else
        echo -e "${YELLOW}⏭️  跳过提交，继续上传现有提交${NC}"
    fi
fi

# 检查远程仓库
if ! git remote get-url origin > /dev/null 2>&1; then
    echo -e "${YELLOW}🔗 未设置GitHub远程仓库${NC}"
    echo ""
    echo "请按照以下步骤操作:"
    echo "1. 在GitHub上创建新仓库 (推荐名称: lottery-prediction)"
    echo "2. 复制仓库URL (HTTPS或SSH)"
    echo ""
    read -p "请输入GitHub仓库URL: " repo_url
    
    if [[ -n "$repo_url" ]]; then
        git remote add origin "$repo_url"
        echo -e "${GREEN}✅ 远程仓库已添加${NC}"
    else
        echo -e "${RED}❌ 无效的仓库URL${NC}"
        exit 1
    fi
fi

echo -e "${BLUE}🚀 准备上传到GitHub...${NC}"
echo "远程仓库: $(git remote get-url origin)"
echo ""

# 上传到GitHub
echo -e "${BLUE}📤 正在推送到GitHub...${NC}"
if git push -u origin master; then
    echo ""
    echo -e "${GREEN}🎉 成功上传到GitHub!${NC}"
    echo ""
    echo "📍 您的项目现在可以在以下地址访问:"
    echo "$(git remote get-url origin | sed 's/\.git$//')"
    echo ""
    echo "🔥 下一步建议:"
    echo "1. 访问GitHub仓库页面"
    echo "2. 添加仓库描述和主题标签"
    echo "3. 设置README预览"
    echo "4. 启用GitHub Pages (可选)"
    echo "5. 邀请协作者 (可选)"
    echo ""
    echo "💡 GitHub功能:"
    echo "• Issues: 提交bug报告和功能请求"
    echo "• Actions: 自动化CI/CD已配置"
    echo "• Releases: 发布版本管理"
    echo "• Wiki: 项目文档扩展"
    echo ""
else
    echo ""
    echo -e "${RED}❌ 上传失败${NC}"
    echo ""
    echo "可能的解决方案:"
    echo "1. 检查网络连接"
    echo "2. 验证GitHub身份认证"
    echo "3. 确认仓库权限"
    echo "4. 检查仓库URL是否正确"
    echo ""
    echo "手动上传命令:"
    echo "git push -u origin master"
    exit 1
fi

echo -e "${GREEN}✨ 上传完成! 项目已成功发布到GitHub${NC}"