#!/usr/bin/env python3
"""
测试_format_size方法
"""

import sys
import os
from pathlib import Path

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

# 设置环境变量以支持无头模式
os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication
from src.main_window import MainWindow

def test_format_size():
    """测试_format_size方法"""
    print("测试_format_size方法...")

    app = QApplication([])

    try:
        window = MainWindow()

        # 测试不同的文件大小
        test_cases = [
            (0, "0 B"),
            (512, "512.0 B"),
            (1024, "1.0 KB"),
            (1536, "1.5 KB"),
            (1024 * 1024, "1.0 MB"),
            (1024 * 1024 * 1024, "1.0 GB"),
        ]

        all_passed = True
        for size_bytes, expected in test_cases:
            result = window._format_size(size_bytes)
            if result == expected:
                print(f"✓ {size_bytes} bytes -> '{result}'")
            else:
                print(f"✗ {size_bytes} bytes -> 期望'{expected}'，实际'{result}'")
                all_passed = False

        if all_passed:
            print("\n✓ _format_size方法测试通过")
            return True
        else:
            print("\n✗ _format_size方法测试失败")
            return False

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if test_format_size():
        print("\n🎉 格式化大小测试通过！")
    else:
        print("\n❌ 格式化大小测试失败！")
        sys.exit(1)
