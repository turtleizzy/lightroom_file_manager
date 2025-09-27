#!/usr/bin/env python3
"""
运行所有测试的脚本
"""

import sys
import os
from pathlib import Path

# 添加项目根目录和src目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "src"))

# 设置环境变量以支持无头模式
os.environ['QT_QPA_PLATFORM'] = 'offscreen'

def run_test(test_name, test_function):
    """运行单个测试"""
    print(f"\n运行测试: {test_name}")
    print("=" * 50)
    try:
        result = test_function()
        if result:
            print(f"✓ {test_name} 测试通过")
            return True
        else:
            print(f"✗ {test_name} 测试失败")
            return False
    except Exception as e:
        print(f"✗ {test_name} 测试异常: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """运行所有测试"""
    print("开始运行文件管理器测试套件...")
    print("=" * 60)

    # 创建一个QApplication实例供所有测试使用
    from PySide6.QtWidgets import QApplication
    app = QApplication([])

    try:
        # 导入所有测试模块并运行主要测试函数
        test_modules = [
            ("应用基础功能", "tests.test_app", "test_imports"),
            ("文件系统功能", "tests.test_app", "test_filesystem"),
            ("UI创建", "tests.test_app", "test_ui_creation"),
            ("格式化大小", "tests.test_format_size", "test_format_size"),
            ("TreeView列显示", "tests.test_tree_columns", "test_tree_columns"),
        ]

        passed_tests = 0
        total_tests = 0

        for module_name, module_path, test_func_name in test_modules:
            try:
                module = __import__(module_path, fromlist=[test_func_name])
                test_function = getattr(module, test_func_name)
                total_tests += 1
                if run_test(f"{module_name}", test_function):
                    passed_tests += 1
            except ImportError as e:
                print(f"✗ 无法导入模块 {module_path}: {e}")
            except Exception as e:
                print(f"✗ 运行模块 {module_path} 时出错: {e}")

        print("\n" + "=" * 60)
        print(f"测试结果: {passed_tests}/{total_tests} 项通过")

        if passed_tests == total_tests:
            print("🎉 所有测试通过！")
            return 0
        else:
            print("❌ 部分测试失败！")
            return 1
    finally:
        app.quit()

if __name__ == "__main__":
    sys.exit(main())
