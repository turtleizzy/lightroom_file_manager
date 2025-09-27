#!/usr/bin/env python3
"""
测试UID目录结构识别功能
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import patch

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from src.filesystem import DirectoryScanner

def create_test_directory_structure(base_path: str):
    """创建测试目录结构"""
    # 创建基础目录
    originals_path = os.path.join(base_path, "Originals", "2025", "2025-01", "2025-01-15")
    os.makedirs(originals_path, exist_ok=True)

    # 创建一些测试文件
    test_file = os.path.join(originals_path, "test.jpg")
    with open(test_file, 'w') as f:
        f.write("test file content")

def test_uid_structure_detection():
    """测试UID结构检测功能"""
    print("测试UID目录结构检测功能...")
    print("=" * 60)

    scanner = DirectoryScanner()

    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"使用临时目录: {temp_dir}")

        # 测试1: 传统结构（直接在根目录下有Originals）
        print("\n测试1: 传统结构 - 根目录直接有Originals")
        create_test_directory_structure(temp_dir)

        result = scanner.find_originals_structure(temp_dir)
        if result and result.name == "Originals":
            print("✓ 传统结构检测成功")
        else:
            print("✗ 传统结构检测失败")
            return False

        # 测试2: UID结构 - 根目录有UID子目录，UID下有Originals
        print("\n测试2: UID结构 - 根目录有UID子目录")
        uid_dir = os.path.join(temp_dir, "a1b2c3d4e5f6g7h8i9j0k1l2m3")
        uid_originals = os.path.join(uid_dir, "Originals", "2025", "2025-02", "2025-02-20")
        os.makedirs(uid_originals, exist_ok=True)

        uid_test_file = os.path.join(uid_originals, "uid_test.jpg")
        with open(uid_test_file, 'w') as f:
            f.write("uid test file content")

        result = scanner.find_originals_structure(temp_dir)
        if result and result.name == "Originals":
            print("✓ UID结构检测成功")
        else:
            print("✗ UID结构检测失败")
            return False

        # 测试3: 没有Originals目录的情况
        print("\n测试3: 没有Originals目录")
        no_originals_dir = os.path.join(temp_dir, "empty_dir")
        os.makedirs(no_originals_dir, exist_ok=True)

        result = scanner.find_originals_structure(no_originals_dir)
        if result is None:
            print("✓ 无Originals目录检测成功")
        else:
            print("✗ 无Originals目录检测失败")
            return False

        # 测试4: UID识别逻辑
        print("\n测试4: UID识别逻辑")
        test_uids = [
            ("a1b2c3d4e5f6g7h8i9j0k1l2", True),  # 有效的UID
            ("Documents", False),                 # 普通目录名
            ("short", False),                     # 太短
            ("12345678901234567890", False),      # 只有数字
            ("abcdefghijklmnop", False),          # 只有字母
            ("", False),                          # 空字符串
        ]

        all_uid_tests_passed = True
        for uid, expected in test_uids:
            result = scanner._is_likely_uid(uid)
            if result == expected:
                print(f"✓ '{uid}' -> {result}")
            else:
                print(f"✗ '{uid}' -> 期望{expected}，实际{result}")
                all_uid_tests_passed = False

        if not all_uid_tests_passed:
            print("✗ UID识别逻辑测试失败")
            return False

        print("\n" + "=" * 60)
        print("🎉 所有UID结构检测测试通过！")
        return True

def test_directory_comparison():
    """测试目录对比功能"""
    print("\n测试目录对比功能...")

    scanner = DirectoryScanner()

    with tempfile.TemporaryDirectory() as temp_dir:
        # 设置源路径和目标路径
        source_path = os.path.join(temp_dir, "source")
        target_path = os.path.join(temp_dir, "target")

        # 创建源目录结构
        create_test_directory_structure(source_path)

        # 创建目标目录结构（模拟已同步的内容）
        target_originals = os.path.join(target_path, "Originals", "2025", "2025-01", "2025-01-15")
        os.makedirs(target_originals, exist_ok=True)

        scanner.set_source_path(source_path)
        scanner.set_target_path(target_path)

        try:
            source_info, target_info = scanner.get_comparison_data()

            if source_info and target_info:
                print("✓ 目录对比功能正常")
                return True
            else:
                print("✗ 目录对比功能异常")
                return False
        except Exception as e:
            print(f"✗ 目录对比功能测试失败: {e}")
            return False

if __name__ == "__main__":
    try:
        if test_uid_structure_detection() and test_directory_comparison():
            print("\n🎉 所有测试完成！")
            sys.exit(0)
        else:
            print("\n❌ 部分测试失败！")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
