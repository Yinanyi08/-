@echo off
chcp 65001 >nul
title 双色球智能预测系统 GitHub 上传工具

echo.
echo 🎯 双色球智能预测系统 GitHub 上传脚本
echo ==============================================
echo.

REM 检查是否在git仓库中
git rev-parse --git-dir >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 当前目录不是git仓库
    pause
    exit /b 1
)

echo 📋 当前项目状态:
git branch --show-current
echo.

REM 检查未提交的更改
git diff-index --quiet HEAD --
if errorlevel 1 (
    echo ⚠️  检测到未提交的更改
    echo 已修改的文件:
    git diff --name-only
    echo.
    set /p commit_choice="是否提交这些更改? (y/n): "
    if /i "%commit_choice%"=="y" (
        git add .
        set /p commit_message="请输入提交信息: "
        git commit -m "!commit_message!"
        echo ✅ 更改已提交
    ) else (
        echo ⏭️  跳过提交，继续上传现有提交
    )
)

REM 检查远程仓库
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo 🔗 未设置GitHub远程仓库
    echo.
    echo 请按照以下步骤操作:
    echo 1. 在GitHub上创建新仓库 ^(推荐名称: lottery-prediction^)
    echo 2. 复制仓库URL ^(HTTPS或SSH^)
    echo.
    set /p repo_url="请输入GitHub仓库URL: "
    
    if not "!repo_url!"=="" (
        git remote add origin "!repo_url!"
        echo ✅ 远程仓库已添加
    ) else (
        echo ❌ 无效的仓库URL
        pause
        exit /b 1
    )
)

echo 🚀 准备上传到GitHub...
git remote get-url origin
echo.

echo 📤 正在推送到GitHub...
git push -u origin master
if errorlevel 0 (
    echo.
    echo 🎉 成功上传到GitHub!
    echo.
    echo 📍 您的项目现在可以在GitHub上访问
    echo.
    echo 🔥 下一步建议:
    echo 1. 访问GitHub仓库页面
    echo 2. 添加仓库描述和主题标签
    echo 3. 设置README预览
    echo 4. 启用GitHub Pages ^(可选^)
    echo 5. 邀请协作者 ^(可选^)
    echo.
    echo 💡 GitHub功能:
    echo • Issues: 提交bug报告和功能请求
    echo • Actions: 自动化CI/CD已配置
    echo • Releases: 发布版本管理
    echo • Wiki: 项目文档扩展
    echo.
) else (
    echo.
    echo ❌ 上传失败
    echo.
    echo 可能的解决方案:
    echo 1. 检查网络连接
    echo 2. 验证GitHub身份认证
    echo 3. 确认仓库权限
    echo 4. 检查仓库URL是否正确
    echo.
    echo 手动上传命令:
    echo git push -u origin master
)

echo.
echo ✨ 脚本执行完成
pause