@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==========================================
echo    安防视频日报整改看板 - 一键启动
echo ==========================================
echo.
echo 正在启动，浏览器会自动打开...
echo 停止服务：在看板窗口按 Ctrl+C 或关闭本窗口
echo.
python -m streamlit run app.py
echo.
pause
