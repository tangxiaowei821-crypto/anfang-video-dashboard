@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==========================================
echo   推送示例项目到 GitHub
echo ==========================================
echo.
echo 使用说明：
echo   1. 先在 GitHub 网页新建一个空仓库（不要勾选初始化 README）
echo   2. 把仓库地址粘贴到下方（https://github.com/用户名/仓库名.git）
echo.

set /p REPO_URL=请输入仓库地址: 

if "%REPO_URL%"=="" (
    echo 未输入地址，已退出。
    pause
    exit /b
)

echo.
echo 正在初始化本地仓库...
if not exist ".git" (
    git init
)

git add .
git commit -m "feat: 安防视频日报整改看板 Streamlit 示例"
git branch -M main
git remote remove origin 2>nul
git remote add origin %REPO_URL%

echo.
echo 正在推送（如弹出登录框，请输入 GitHub 用户名 + Personal Access Token）...
git push -u origin main

echo.
echo ==========================================
echo   完成！刷新你的 GitHub 仓库页面即可看到文件
echo ==========================================
pause
