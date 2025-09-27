#!/bin/bash

# 文件管理器启动脚本

echo "启动文件管理器..."

# 检查uv是否安装
if ! command -v uv &> /dev/null; then
    echo "错误: uv 未安装。请先安装 uv: https://github.com/astral-sh/uv"
    exit 1
fi

# 检查ifuse是否安装
if ! command -v ifuse &> /dev/null; then
    echo "警告: ifuse 未安装。将无法挂载iOS设备。"
    echo "请安装ifuse: sudo apt install ifuse (Ubuntu/Debian)"
    echo ""
fi

# 运行应用程序
cd "$(dirname "$0")"
uv run python src/main.py
