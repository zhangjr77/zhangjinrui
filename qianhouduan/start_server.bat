@echo off
REM 启动后端服务（允许局域网访问）
cd /d "%~dp0backend"
call ..\.venv\Scripts\activate.bat
echo.
echo ============================================
echo 后端服务启动中...
echo ============================================
echo.
python app.py
pause
