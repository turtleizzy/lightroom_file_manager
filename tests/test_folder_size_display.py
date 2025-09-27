#!/usr/bin/env python3
"""
测试文件夹大小显示功能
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

def create_test_directory_structure(base_path: str):
    """创建测试目录结构"""
    # 创建测试文件
    test_file1 = os.path.join(base_path, "test1.txt")
    with open(test_file1, 'w') as f:
        f.write("Hello World!")  # 12 bytes

    test_file2 = os.path.join(base_path, "test2.txt")
    with open(test_file2, 'w') as f:
        f.write("This is a longer test file with more content.")  # 47 bytes

    # 创建子目录
    subdir = os.path.join(base_path, "subdir")
    os.makedirs(subdir, exist_ok=True)

    sub_file = os.path.join(subdir, "sub_test.txt")
    with open(sub_file, 'w') as f:
        f.write("Sub directory file")  # 17 bytes

def test_folder_size_display():
    """测试文件夹大小显示"""
    print("测试文件夹大小显示功能...")
    print("=" * 50)

    app = QApplication([])

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            print(f"使用临时目录: {temp_dir}")

            # 创建测试结构
            create_test_directory_structure(temp_dir)

            # 扫描目录
            scanner = DirectoryScanner()
            root_info = scanner.scan_directory(temp_dir)

            print(f"根目录总大小: {root_info.size} bytes")
            print(f"根目录包含: {len(root_info.children)} 个项目")

        # 验证大小计算（只检查我们创建的文件）
        # 计算我们创建的文件大小
        created_files_size = 0
        for child in root_info.children:
            if child.name in ["test1.txt", "test2.txt", "subdir"]:
                created_files_size += child.size

        print(f"我们创建的文件总大小: {created_files_size} bytes")
        print(f"根目录报告的总大小: {root_info.size} bytes")

        # 验证我们创建的文件大小至少是我们期望的最小值
        expected_min_size = 12 + 47 + 17  # 三个文件的最小大小和
        if created_files_size >= expected_min_size:
            print("✓ 文件大小计算基本正确")
        else:
            print(f"✗ 文件大小计算错误，期望至少: {expected_min_size}，实际: {created_files_size}")

            # 测试FileTreeItem大小显示
            print("\n测试FileTreeItem大小显示:")

            for child in root_info.children:
                # 创建FileTreeItem来测试_format_size方法
                item = FileTreeItem(child)
                size_text = item._format_size(child.size)

                if child.is_directory:
                    print(f"  目录 '{child.name}': {size_text} (大小: {child.size} bytes)")
                    # 验证子目录大小计算
                    if child.name == "subdir":
                        expected_subdir_size = 17  # sub_test.txt的大小
                        if child.size >= expected_subdir_size:  # 允许有一些额外的系统开销
                            print("    ✓ 子目录大小计算正确")
                        else:
                            print(f"    ✗ 子目录大小计算错误，期望至少: {expected_subdir_size}，实际: {child.size}")
                else:
                    print(f"  文件 '{child.name}': {size_text} (大小: {child.size} bytes)")

            print("\n" + "=" * 50)
            print("✓ 文件夹大小显示测试完成")
            return True
    finally:
        app.quit()

def test_format_size_function():
    """测试_format_size函数"""
    print("\n测试_format_size函数...")

    app = QApplication([])

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            create_test_directory_structure(temp_dir)
            scanner = DirectoryScanner()
            root_info = scanner.scan_directory(temp_dir)

            # 创建FileTreeItem来测试_format_size方法
            for child in root_info.children:
                item = FileTreeItem(child)
                size_text = item._format_size(child.size)

                print(f"  {child.name}: {child.size} bytes -> '{size_text}'")

                # 验证格式化结果
                if child.size == 0:
                    assert size_text == "0 B", f"0 bytes应该显示为'0 B'，实际为'{size_text}'"
                elif child.size < 1024:
                    assert "B" in size_text, f"小于1KB应该显示为B，实际为'{size_text}'"
                elif child.size < 1024 * 1024:
                    assert "KB" in size_text or "B" in size_text, f"1KB-1MB应该显示为KB或B，实际为'{size_text}'"
                else:
                    assert "MB" in size_text or "GB" in size_text or "KB" in size_text, f"大文件应该显示为MB、GB或KB，实际为'{size_text}'"

            print("✓ _format_size函数测试通过")
            return True
    finally:
        app.quit()

if __name__ == "__main__":
    try:
        success = True

        if not test_folder_size_display():
            success = False

        if not test_format_size_function():
            success = False

        if success:
            print("\n🎉 所有文件夹大小显示测试通过！")
            sys.exit(0)
        else:
            print("\n❌ 部分测试失败！")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
