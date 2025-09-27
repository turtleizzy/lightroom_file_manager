#!/usr/bin/env python3
"""
测试TreeWidget列显示功能
"""

import sys
import os
from pathlib import Path

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from src.main_window import MainWindow

def test_tree_columns():
    """测试TreeWidget列显示"""
    print("测试TreeWidget列显示...")

    # 设置环境变量以支持无头模式
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'

    app = QApplication([])

    try:
        window = MainWindow()

        # 检查树形控件的列数
        for tree_name, tree in [("sourceTree", window.ui.sourceTree), ("targetTree", window.ui.targetTree)]:
            model = tree.model()
            if model:
                column_count = model.columnCount()
                header_labels = [model.headerData(i, Qt.Horizontal) for i in range(column_count)]
            else:
                column_count = 0
                header_labels = []

            print(f"\n{tree_name} 列信息:")
            print(f"  列数: {column_count}")
            print(f"  列标题: {header_labels}")

            expected_labels = ["名称", "大小", "修改时间", "选择"]
            if column_count == 4 and header_labels == expected_labels:
                print(f"✓ {tree_name} 列设置正确")
            else:
                print(f"✗ {tree_name} 列设置错误")
                return False

        print("\n✓ 所有TreeWidget列设置正确")
        return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if test_tree_columns():
        print("\n🎉 TreeWidget列测试通过！")
        sys.exit(0)
    else:
        print("\n❌ TreeWidget列测试失败！")
        sys.exit(1)
