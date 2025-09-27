#!/usr/bin/env python3
"""
简单测试文件夹大小显示功能
"""

import sys
import os
import tempfile
from pathlib import Path

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

# 设置环境变量以支持无头模式
os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication
from src.filesystem import DirectoryScanner
from src.main_window import FileTreeItem

def test_simple():
    """简单测试"""
    print("简单测试文件夹大小显示...")

    app = QApplication([])

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            # 创建测试文件
            test_file = os.path.join(temp_dir, "test.txt")
            with open(test_file, 'w') as f:
                f.write("Hello World!")  # 12 bytes

            # 扫描目录
            scanner = DirectoryScanner()
            root_info = scanner.scan_directory(temp_dir)

            print(f"找到 {len(root_info.children)} 个项目")

            for child in root_info.children:
                print(f"项目: {child.name}, 大小: {child.size} bytes")

                # 创建FileTreeItem测试显示
                item = FileTreeItem(child)
                size_text = item._format_size(child.size)
                print(f"  显示格式: {size_text}")

                if child.is_directory:
                    print("  这是一个目录，现在显示实际大小而不是项目数量")
                else:
                    print("  这是一个文件")

            print("✓ 测试完成")
            return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if test_simple():
        print("\n🎉 简单测试通过！")
    else:
        print("\n❌ 简单测试失败！")
        sys.exit(1)
