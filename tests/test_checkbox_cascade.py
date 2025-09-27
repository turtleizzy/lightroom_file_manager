#!/usr/bin/env python3
"""
测试checkbox级联选择功能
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
from PySide6.QtCore import Qt
from src.main_window import MainWindow

def test_checkbox_cascade():
    """测试checkbox级联选择功能"""
    print("测试checkbox级联选择功能...")

    app = QApplication([])

    try:
        window = MainWindow()

        with tempfile.TemporaryDirectory() as temp_dir:
            # 创建测试目录结构
            root_dir = os.path.join(temp_dir, "test_root")
            os.makedirs(root_dir, exist_ok=True)

            # 创建子目录和文件
            sub_dir = os.path.join(root_dir, "subdir")
            os.makedirs(sub_dir, exist_ok=True)

            test_file1 = os.path.join(root_dir, "file1.txt")
            test_file2 = os.path.join(sub_dir, "file2.txt")

            with open(test_file1, 'w') as f:
                f.write("file1 content")
            with open(test_file2, 'w') as f:
                f.write("file2 content")

            # 设置源路径并刷新
            window.directory_scanner.set_source_path(root_dir)
            window._refresh_trees()

            # 获取模型
            model = window.source_model
            filter_model = window.source_filter_model

            print("目录结构:")
            root_index = model.index(0, 0)
            print(f"  根目录: {model.data(root_index)}")
            print(f"  模型行数: {model.rowCount()}")

            # 获取各个项目的checkbox数据
            root_checkbox_index = filter_model.index(0, 3)  # 选择列
            root_checkbox_state = filter_model.data(root_checkbox_index, Qt.CheckStateRole)

            # 获取子目录的checkbox数据
            subdir_index = filter_model.index(0, 0, root_checkbox_index)
            subdir_checkbox_state = filter_model.data(filter_model.index(0, 3, subdir_index), Qt.CheckStateRole)

            # 获取文件的checkbox数据
            file1_index = filter_model.index(1, 0, root_checkbox_index)
            file1_checkbox_state = filter_model.data(filter_model.index(1, 3, file1_index), Qt.CheckStateRole)

            print(f"\n初始状态:")
            print(f"  根目录checkbox: {root_checkbox_state}")
            print(f"  子目录checkbox: {subdir_checkbox_state}")
            print(f"  文件1checkbox: {file1_checkbox_state}")

            # 测试1: 选中根目录checkbox
            print("\n测试1: 选中根目录checkbox")
            filter_model.setData(root_checkbox_index, Qt.Checked, Qt.CheckStateRole)

            # 重新获取状态
            root_checkbox_state = filter_model.data(root_checkbox_index, Qt.CheckStateRole)
            subdir_checkbox_state = filter_model.data(filter_model.index(0, 3, subdir_index), Qt.CheckStateRole)
            file1_checkbox_state = filter_model.data(filter_model.index(1, 3, file1_index), Qt.CheckStateRole)

            print(f"  根目录checkbox: {root_checkbox_state}")
            print(f"  子目录checkbox: {subdir_checkbox_state}")
            print(f"  文件1checkbox: {file1_checkbox_state}")

            # 验证所有子项都被选中
            if (root_checkbox_state == Qt.Checked and
                subdir_checkbox_state == Qt.Checked and
                file1_checkbox_state == Qt.Checked):
                print("✓ 根目录选中时所有子项都被选中")
            else:
                print("✗ 根目录选中时子项状态不正确")
                return False

            # 测试2: 取消选中根目录checkbox
            print("\n测试2: 取消选中根目录checkbox")
            filter_model.setData(root_checkbox_index, Qt.Unchecked, Qt.CheckStateRole)

            # 重新获取状态
            root_checkbox_state = filter_model.data(root_checkbox_index, Qt.CheckStateRole)
            subdir_checkbox_state = filter_model.data(filter_model.index(0, 3, subdir_index), Qt.CheckStateRole)
            file1_checkbox_state = filter_model.data(filter_model.index(1, 3, file1_index), Qt.CheckStateRole)

            print(f"  根目录checkbox: {root_checkbox_state}")
            print(f"  子目录checkbox: {subdir_checkbox_state}")
            print(f"  文件1checkbox: {file1_checkbox_state}")

            # 验证所有子项都被取消选中
            if (root_checkbox_state == Qt.Unchecked and
                subdir_checkbox_state == Qt.Unchecked and
                file1_checkbox_state == Qt.Unchecked):
                print("✓ 根目录取消选中时所有子项都被取消选中")
            else:
                print("✗ 根目录取消选中时子项状态不正确")
                return False

            # 测试3: 选中一个子项，检查父级状态
            print("\n测试3: 选中一个子项，检查父级状态")
            filter_model.setData(filter_model.index(1, 3, file1_index), Qt.Checked, Qt.CheckStateRole)

            # 重新获取状态
            root_checkbox_state = filter_model.data(root_checkbox_index, Qt.CheckStateRole)
            subdir_checkbox_state = filter_model.data(filter_model.index(0, 3, subdir_index), Qt.CheckStateRole)
            file1_checkbox_state = filter_model.data(filter_model.index(1, 3, file1_index), Qt.CheckStateRole)

            print(f"  根目录checkbox: {root_checkbox_state}")
            print(f"  子目录checkbox: {subdir_checkbox_state}")
            print(f"  文件1checkbox: {file1_checkbox_state}")

            # 验证父级变为部分选中状态
            if (root_checkbox_state == Qt.PartiallyChecked and
                file1_checkbox_state == Qt.Checked and
                subdir_checkbox_state == Qt.Unchecked):
                print("✓ 部分选中子项时父级显示部分选中状态")
            else:
                print("✗ 部分选中子项时父级状态不正确")
                return False

            print("\n✓ checkbox级联选择功能测试通过")
            return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        app.quit()

if __name__ == "__main__":
    if test_checkbox_cascade():
        print("\n🎉 checkbox级联选择功能测试通过！")
    else:
        print("\n❌ checkbox级联选择功能测试失败！")
        sys.exit(1)
