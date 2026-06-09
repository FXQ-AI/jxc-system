@echo off
chcp 65001 > nul
echo.
echo ========================================
echo    进销存管理系统 - Windows启动脚本
echo ========================================
echo.

cd /d "%~dp0"

echo [1/3] 检查Python环境...
python --version > nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.x
    pause
    exit /b 1
)

echo [2/3] 检查依赖包...
pip show flask > nul 2>&1
if errorlevel 1 (
    echo [提示] 正在安装依赖包...
    pip install -r requirements.txt
)

echo [3/3] 初始化数据库...
python init_db.py

echo.
echo 正在启动服务...
echo 访问地址: http://127.0.0.1:5000
echo.
echo 按 Ctrl+C 停止服务
echo.

python app.py

pause
