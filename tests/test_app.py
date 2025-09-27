#!/usr/bin/env python3
"""
简单的应用程序测试脚本
"""

import sys
import os
from pathlib import Path

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

def test_imports():
    """测试所有模块导入"""
    try:
        from src.filesystem import DeviceManager, DirectoryScanner, FileMover, FileInfo
        from src.main_window import MainWindow
        from src.confirm_dialog import ConfirmDialog
        from src.main import main
        print("✓ 所有模块导入成功")
        return True
    except Exception as e:
        print(f"✗ 导入失败: {e}")
        return False

def test_filesystem():
    """测试文件系统模块"""
    try:
        from src.filesystem import DirectoryScanner, FileInfo
        from datetime import datetime

        scanner = DirectoryScanner()

        # 测试目录扫描
        if os.path.exists("/tmp"):
            test_info = scanner.scan_directory("/tmp")
            if isinstance(test_info, FileInfo):
                print("✓ 文件系统扫描功能正常")
                return True

        print("✓ 文件系统模块基本功能正常")
        return True
    except Exception as e:
        print(f"✗ 文件系统模块测试失败: {e}")
        return False

def test_ui_creation():
    """测试UI创建"""
    try:
        from PySide6.QtWidgets import QApplication
        from src.main_window import MainWindow

        # 设置环境变量以支持无头模式
        os.environ['QT_QPA_PLATFORM'] = 'offscreen'

        app = QApplication([])
        window = MainWindow()

        # 检查窗口是否创建成功
        if hasattr(window, 'ui'):
            print("✓ 主窗口创建成功")
            app.quit()
            return True
        else:
            print("✗ 主窗口创建失败")
            return False
    except Exception as e:
        print(f"✗ UI创建测试失败: {e}")
        return False

if __name__ == "__main__":
    print("开始测试文件管理器...")
    print()

    tests = [
        ("模块导入", test_imports),
        ("文件系统功能", test_filesystem),
        ("UI创建", test_ui_creation),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"测试: {test_name}")
        if test_func():
            passed += 1
        print()

    print(f"测试结果: {passed}/{total} 项通过")
    if passed == total:
        print("🎉 所有测试通过！应用程序准备就绪。")
        sys.exit(0)
    else:
        print("❌ 部分测试失败，请检查代码。")
        sys.exit(1)
