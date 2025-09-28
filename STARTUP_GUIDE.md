# 文件管理器启动指南

## 快速开始

### 1. 确保环境正确

```bash
# 检查Python 3
python3 --version

# 检查PySide6
python3 -c "import PySide6; print('PySide6 OK')"

# 检查ifuse（可选，用于iOS设备）
which ifuse
```

### 2. 使用启动脚本（推荐）

```bash
# 在项目根目录运行
cd /wr/file_manager

# 运行主启动脚本
./start.sh

# 或运行简化启动脚本
./run.sh
```

### 3. 使用uv虚拟环境（推荐）

```bash
# 使用uv虚拟环境运行（最佳选择）
uv run lightroom-file-manager

# 或使用uv运行Python脚本
uv run python src/main.py
```

### 4. 启动脚本功能

启动脚本会自动执行以下检查：

- ✅ **conda环境检测**：自动检测并激活conda base环境
- ✅ **uv环境检测**：优先使用uv虚拟环境运行应用程序
- ✅ **依赖检查**：验证PySide6和qdarkstyle是否可用
- ✅ **iOS支持检查**：检查ifuse是否安装（如需iOS设备支持）
- ✅ **路径设置**：自动切换到正确的工作目录
- ✅ **错误处理**：提供清晰的错误信息和解决建议
- ✅ **智能回退**：按优先级回退到最佳可用环境
- ✅ **确认机制**：在错误情况下需要用户确认，防止意外退出

## 故障排除

### 问题1：启动脚本显示"Python 3 环境正常"但程序无法启动

**可能原因**：GUI环境问题

**解决方案**：
```bash
# 在图形界面环境下运行
# 或者设置DISPLAY环境变量
export DISPLAY=:0
./run.sh
```

### 问题2：依赖检查失败

**PySide6未安装**：
```bash
# 使用uv安装（推荐）
uv add PySide6 qdarkstyle

# 或使用pip
pip install PySide6 qdarkstyle
```

**iOS设备支持缺失**：
```bash
# Ubuntu/Debian
sudo apt install ifuse

# macOS (使用Homebrew)
brew install ifuse
```

**uv未安装**：
```bash
# 安装uv
curl -LsSf https://astral.sh/uv/install.sh | sh
# 或访问: https://github.com/astral-sh/uv

# 在conda环境中安装uv
conda install -c conda-forge uv
```

**conda激活失败**：
```bash
# 手动激活conda
conda activate base

# 或者重新初始化conda
source ~/.bashrc  # 或 ~/.zshrc
```

**conda base环境不存在**：
```bash
# 创建conda环境
conda create -n base python=3.9
conda activate base
```

### 问题3：权限问题

```bash
# 确保脚本可执行
chmod +x start.sh run.sh

# 检查设备权限（如需iOS设备支持）
lsusb  # 检查设备是否识别
```

## 高级用法

### 使用uv运行

```bash
# 使用uv虚拟环境运行（推荐）
uv run lightroom-file-manager

# 使用uv运行Python脚本
uv run python src/main.py

# 直接运行（如果依赖已安装）
python3 src/main.py
```

### 开发模式

```bash
# 运行所有测试
uv run python run_tests.py

# 运行单个测试
uv run python tests/test_app.py

# 安装开发依赖
uv sync --dev
```

### 虚拟环境管理

```bash
# 创建虚拟环境
uv venv

# 激活虚拟环境
source .venv/bin/activate

# 安装依赖到虚拟环境
uv sync

# 退出虚拟环境
deactivate
```

## 脚本说明

### start.sh vs run.sh

| 特性 | start.sh | run.sh |
|------|----------|--------|
| uv支持 | ✅ 完整 | ✅ 完整 |
| 依赖检查 | ✅ 完整 | ✅ 基本 |
| 错误处理 | ✅ 详细 | ✅ 基本 |
| 路径处理 | ✅ 自动 | ✅ 自动 |
| ifuse检查 | ✅ | ✅ |
| 回退机制 | ✅ 系统Python | ✅ 系统Python |
| 推荐使用 | 开发环境 | 生产环境 |

### 环境优先级

启动脚本按以下优先级选择运行环境：

1. **🎯 uv + conda**：conda base环境中的uv虚拟环境（最佳）
2. **🎯 uv + 系统**：系统环境中的uv（次佳）
3. **🎯 conda**：conda base环境中的Python（备用）
4. **⚠️ 系统Python**：系统Python环境（最后选择）

| 特性 | uv + conda | uv + 系统 | conda | 系统Python |
|------|------------|-----------|-------|------------|
| 依赖隔离 | ✅ 完全隔离 | ✅ 完全隔离 | ✅ 环境隔离 | ❌ 共享 |
| 版本管理 | ✅ 精确控制 | ✅ 精确控制 | ✅ 环境级别 | ❌ 系统级别 |
| 启动速度 | ✅ 快速 | ✅ 快速 | ✅ 标准 | ✅ 标准 |
| 推荐指数 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |

## 系统要求

- **操作系统**：Linux (Ubuntu 18.04+), macOS 10.15+
- **Python**：3.8+
- **内存**：至少512MB可用内存
- **存储**：至少100MB可用空间
- **显示**：支持GUI的显示环境

## 支持的设备

- ✅ **Android设备**：通过MTP/ADB
- ✅ **iOS设备**：通过ifuse（需要安装）
- ✅ **本地存储**：任何可访问的目录

## 技术支持

如果遇到问题，请：

1. 检查系统日志：`journalctl -u your-service`
2. 查看应用程序输出的错误信息
3. 确认所有依赖都已正确安装
4. 验证设备连接和权限设置

启动脚本会自动诊断常见问题并提供解决建议。
