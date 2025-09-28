#!/bin/bash

# 文件管理器启动脚本 - 支持conda环境和uv虚拟环境
# 一键启动文件管理器应用程序

# 确认函数
confirm_exit() {
    echo ""
    echo "按回车键确认退出，或按Ctrl+C取消..."
    read -r
}

# 检查是否在交互式终端中
is_interactive() {
    [[ $- == *i* ]]
}

echo "=========================================="
echo "     文件管理器启动器"
echo "=========================================="

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$SCRIPT_DIR"

echo "项目根目录: $PROJECT_ROOT"

# 初始化环境变量
CONDA_ACTIVATED=false
UV_AVAILABLE=false

# 检查conda是否可用并尝试激活base环境
echo "检查conda环境..."
if command -v conda &> /dev/null; then
    echo "检测到conda，尝试激活base环境..."

    # 获取conda base路径
    CONDA_BASE=$(conda info --base 2>/dev/null)
    if [ $? -eq 0 ] && [ -n "$CONDA_BASE" ]; then
        echo "conda base路径: $CONDA_BASE"

        # 检查conda是否已激活
        if [[ -z "${CONDA_DEFAULT_ENV:-}" ]]; then
            # 尝试激活conda base环境
            if source "$CONDA_BASE/etc/profile.d/conda.sh" && conda activate base &> /dev/null; then
                echo "✅ conda base环境激活成功"
                CONDA_ACTIVATED=true
            else
                echo "⚠️ 无法激活conda base环境，尝试直接使用conda路径..."
                # 尝试直接使用conda路径中的命令
                export PATH="$CONDA_BASE/bin:$PATH"
                if command -v uv &> /dev/null; then
                    echo "✅ 在conda路径中找到uv"
                    CONDA_ACTIVATED=true
                fi
            fi
        else
            echo "ℹ️ conda环境已激活: ${CONDA_DEFAULT_ENV:-}"
            CONDA_ACTIVATED=true
        fi
    else
        echo "⚠️ 无法获取conda base路径"
    fi
else
    echo "ℹ️ 未检测到conda"
fi

# 检查uv是否可用（在conda环境中）
echo "检查uv环境..."
if command -v uv &> /dev/null; then
    echo "✅ uv 可用"
    UV_AVAILABLE=true
else
    echo "❌ uv 不可用"
fi

# 根据环境情况选择运行方式
if [ "$UV_AVAILABLE" = true ]; then
    echo "🎯 使用uv虚拟环境启动"

    # 检查ifuse（可选，用于iOS设备挂载）
    if ! command -v ifuse &> /dev/null; then
        echo "警告: ifuse 未安装。将无法挂载iOS设备。"
        echo "如需iOS设备支持，请安装: sudo apt install ifuse"
        echo ""
    fi

    # 使用uv运行应用程序
    echo "启动文件管理器 (使用uv虚拟环境)..."
    echo "=========================================="
    cd "$PROJECT_ROOT"
    uv run python src/main.py

elif [ "$CONDA_ACTIVATED" = true ]; then
    echo "🎯 使用conda环境启动"

    # 在conda环境中检查Python
    if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
        echo "错误: 在conda环境中未找到Python解释器"
        echo "请确保conda base环境中已安装Python"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    # 选择Python解释器
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
    else
        echo "错误: 无法确定Python命令"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    echo "使用Python解释器: $PYTHON_CMD"

    # 检查依赖
    if ! $PYTHON_CMD -c "import PySide6" &> /dev/null; then
        echo "错误: 未找到PySide6库"
        echo "请在conda环境中安装: conda install pyside6"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    echo "依赖检查通过"
    cd "$PROJECT_ROOT/src"
    $PYTHON_CMD main.py

else
    echo "🎯 使用系统环境启动"

    # 系统Python检查
    if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
        echo "错误: 未找到Python解释器"
        echo "请确保已安装Python 3.8或更高版本"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    # 选择Python解释器
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
    else
        echo "错误: 无法确定Python命令"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    echo "使用Python解释器: $PYTHON_CMD"

    # 检查依赖
    if ! $PYTHON_CMD -c "import PySide6" &> /dev/null; then
        echo "错误: 未找到PySide6库"
        echo "请安装PySide6: pip install PySide6"
        if is_interactive; then confirm_exit; fi
        exit 1
    fi

    echo "依赖检查通过"
    cd "$PROJECT_ROOT/src"
    $PYTHON_CMD main.py
fi

# 检查退出码
EXIT_CODE=$?
echo "=========================================="
if [ $EXIT_CODE -eq 0 ]; then
    echo "文件管理器已正常退出"
else
    echo "文件管理器异常退出 (退出码: $EXIT_CODE)"
fi

echo "=========================================="
exit $EXIT_CODE
