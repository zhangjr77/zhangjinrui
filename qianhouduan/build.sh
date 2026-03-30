#!/bin/bash
# Render build script

# 确保依赖已安装
pip install -r requirements.txt

# 检查前端文件是否存在
if [ ! -f "frontend/index.html" ]; then
    echo "Error: frontend/index.html not found!"
    exit 1
fi

echo "Build completed successfully!"
