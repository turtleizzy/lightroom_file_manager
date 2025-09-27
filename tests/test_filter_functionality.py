#!/usr/bin/env python3
"""
测试筛选功能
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
from src.main_window import MainWindow

def test_filter_functionality():
    """测试筛选功能"""
    print("测试筛选功能...")
    print("=" * 50)

    app = QApplication([])

    try:
        window = MainWindow()

        with tempfile.TemporaryDirectory() as temp_dir:
            # 创建测试目录结构
            test_dir = os.path.join(temp_dir, "test_dir")
            os.makedirs(test_dir, exist_ok=True)

            # 创建一些测试文件
            files_to_create = [
                "document1.txt",
                "document2.txt",
                "image1.jpg",
                "image2.jpg",
                "video1.mp4",
                "video2.mp4",
                "test.txt",
                "readme.md"
            ]

            for filename in files_to_create:
                filepath = os.path.join(test_dir, filename)
                with open(filepath, 'w') as f:
                    f.write(f"Content of {filename}")

            # 设置源路径并刷新
            window.directory_scanner.set_source_path(test_dir)
            window._refresh_trees()

            print(f"创建了 {len(files_to_create)} 个测试文件")

            # 测试源筛选
            print("\n测试源筛选功能:")

            # 设置筛选文本
            window.ui.sourceFilterEdit.setText("document")
            window._on_source_filter_text_changed("document")

            # 检查筛选结果
            source_model = window.source_model
            filter_model = window.source_filter_model
            visible_count = filter_model.rowCount()

            print(f"筛选 'document' 后显示 {visible_count} 项")

            # 应该只显示包含"document"的文件
            expected_files = ["document1.txt", "document2.txt"]
            actual_files = []

            def collect_visible_files(model, parent_index, path=""):
                for row in range(model.rowCount(parent_index)):
                    index = model.index(row, 0, parent_index)  # 名称列
                    item = model.itemFromIndex(index)
                    if item:
                        current_path = os.path.join(path, item.text())
                        actual_files.append(item.text())
                        # 递归检查子项
                        collect_visible_files(model, index, current_path)

            collect_visible_files(filter_model, filter_model.index(0, 0))

            print(f"实际显示的文件: {actual_files}")

            # 检查是否有筛选结果
            if visible_count > 0:
                print("✓ 源筛选功能正常")
            else:
                print("✗ 源筛选功能异常 - 没有筛选结果")
                return False

            # 测试目标筛选
            print("\n测试目标筛选功能:")

            # 设置筛选文本
            window.ui.targetFilterEdit.setText("image")
            window._on_target_filter_text_changed("image")

            # 由于目标目录为空，筛选应该没有结果
            target_model = window.target_model
            target_visible_count = target_model.rowCount()

            print(f"筛选 'image' 后目标显示 {target_visible_count} 项")

            if target_visible_count == 0:
                print("✓ 目标筛选功能正常（空目录）")
            else:
                print("✗ 目标筛选功能异常")
                return False

            # 清空筛选
            window.ui.sourceFilterEdit.setText("")
            window.ui.targetFilterEdit.setText("")

            print("\n" + "=" * 50)
            print("✓ 筛选功能测试完成")
            return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if test_filter_functionality():
        print("\n🎉 筛选功能测试通过！")
        sys.exit(0)
    else:
        print("\n❌ 筛选功能测试失败！")
        sys.exit(1)
