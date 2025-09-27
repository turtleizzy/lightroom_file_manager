#!/usr/bin/env python3
"""
简单筛选测试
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
from PySide6.QtCore import QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem
from src.main_window import MainWindow

def simple_filter_test():
    """简单筛选测试"""
    print("简单筛选测试...")

    app = QApplication([])

    try:
        window = MainWindow()

        with tempfile.TemporaryDirectory() as temp_dir:
            # 创建测试文件
            test_files = ["document1.txt", "document2.txt", "image1.jpg"]
            for filename in test_files:
                filepath = os.path.join(temp_dir, filename)
                with open(filepath, 'w') as f:
                    f.write(f"Content of {filename}")

            # 设置源路径并刷新
            window.directory_scanner.set_source_path(temp_dir)
            window._refresh_trees()

            print(f"创建了 {len(test_files)} 个测试文件")

            # 测试筛选功能
            print("\n测试筛选功能:")

            # 设置筛选
            window.ui.sourceFilterEdit.setText("document")
            window._on_source_filter_text_changed("document")

            # 检查筛选模型
            filter_model = window.source_filter_model
            print(f"筛选模型行数: {filter_model.rowCount()}")

            # 检查根项目的子项目数
            root_index = filter_model.index(0, 0)
            if root_index.isValid():
                child_count = filter_model.rowCount(root_index)
                print(f"根项目子项目数: {child_count}")

                visible_items = []
                for i in range(child_count):
                    child_index = filter_model.index(i, 0, root_index)
                    item_text = filter_model.data(child_index)
                    visible_items.append(item_text)
                    print(f"  子项目 {i}: {item_text}")

                # 验证筛选结果
                if "document1.txt" in visible_items and "document2.txt" in visible_items and "image1.jpg" not in visible_items:
                    print("✓ 筛选功能正常 - 只显示包含'document'的文件")
                else:
                    print("✗ 筛选功能异常")
                    return False

            # 清空筛选
            window.ui.sourceFilterEdit.setText("")
            window._on_source_filter_text_changed("")

            # 再次检查清空筛选后的结果
            root_index = filter_model.index(0, 0)
            if root_index.isValid():
                child_count = filter_model.rowCount(root_index)
                print(f"清空筛选后根项目子项目数: {child_count}")

                if child_count == 3:  # 应该显示所有3个文件
                    print("✓ 清空筛选功能正常")
                else:
                    print("✗ 清空筛选功能异常")
                    return False

            print("\n✓ 简单筛选测试完成")
            return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if simple_filter_test():
        print("\n🎉 简单筛选测试通过！")
    else:
        print("\n❌ 简单筛选测试失败！")
        sys.exit(1)
