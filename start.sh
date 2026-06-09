#!/bin/bash
# 进销存管理系统 - Linux/Mac启动脚本

echo "========================================"
echo "   进销存管理系统 - 启动脚本"
echo "========================================"
echo ""

cd "$(dirname "$0")"

echo "[1/3] 检查Python环境..."
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "[错误] 未找到Python，请先安装Python 3.x"
        exit 1
    fi
    PYTHON=python
else
    PYTHON=python3
fi

echo "[2/3] 检查依赖包..."
$PYTHON -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[提示] 正在安装依赖包..."
    pip install -r requirements.txt
fi

echo "[3/3] 初始化数据库..."
$PYTHON init_db.py

echo ""
echo "正在启动服务..."
echo "访问地址: http://127.0.0.1:5000"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

$PYTHON app.py
