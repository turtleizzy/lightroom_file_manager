#!/usr/bin/env python3
"""
测试挂载验证功能
"""

import sys
import os
import tempfile
import subprocess
from pathlib import Path
from unittest.mock import patch, MagicMock

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from src.filesystem import DeviceManager

def test_mount_validation_with_mock():
    """使用Mock测试挂载验证功能"""
    print("测试挂载验证功能...")
    print("=" * 50)

    device_manager = DeviceManager()

    # 测试1: 模拟ifuse命令不存在
    print("测试1: 模拟ifuse命令不存在")
    with patch('subprocess.run') as mock_run:
        mock_run.side_effect = FileNotFoundError("ifuse not found")

        result = device_manager.mount_device()
        expected_error = "ifuse命令未找到，请先安装ifuse: sudo apt install ifuse"

        assert result[0] is None, f"期望挂载点为None，实际为{result[0]}"
        assert expected_error in result[1], f"期望错误信息包含'{expected_error}'，实际为'{result[1]}'"
        print("✓ ifuse命令不存在测试通过")

    # 测试2: 模拟returncode==0但stderr有错误信息
    print("\n测试2: 模拟returncode==0但stderr有错误信息")
    with patch('subprocess.run') as mock_run, \
         patch('os.path.exists', return_value=True), \
         patch('os.makedirs'), \
         patch('os.listdir', return_value=['Documents']):

        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stderr = "No device found, is it connected?"
        mock_run.return_value = mock_result

        result = device_manager.mount_device()

        assert result[0] is None, f"期望挂载点为None，实际为{result[0]}"
        assert "设备未连接" in result[1], f"期望错误信息包含'设备未连接'，实际为'{result[1]}'"
        print("✓ stderr错误信息检测测试通过")

    # 测试3: 模拟挂载点不存在
    print("\n测试3: 模拟挂载点不存在")
    with patch('subprocess.run') as mock_run, \
         patch('os.makedirs'):

        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stderr = ""
        mock_run.return_value = mock_result

        with patch('os.path.exists', return_value=False):
            result = device_manager.mount_device()

            assert result[0] is None, f"期望挂载点为None，实际为{result[0]}"
            assert "挂载点目录不存在" in result[1], f"期望错误信息包含'挂载点目录不存在'，实际为'{result[1]}'"
            print("✓ 挂载点不存在检测测试通过")

    # 测试4: 模拟挂载点为空
    print("\n测试4: 模拟挂载点为空")
    with patch('subprocess.run') as mock_run, \
         patch('os.makedirs'), \
         patch('os.path.exists', return_value=True):

        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stderr = ""
        mock_run.return_value = mock_result

        with patch('os.listdir', return_value=[]):
            result = device_manager.mount_device()

            assert result[0] is None, f"期望挂载点为None，实际为{result[0]}"
            assert "挂载点为空" in result[1], f"期望错误信息包含'挂载点为空'，实际为'{result[1]}'"
            print("✓ 挂载点为空检测测试通过")

    # 测试5: 模拟成功挂载
    print("\n测试5: 模拟成功挂载")
    with patch('subprocess.run') as mock_run, \
         patch('os.makedirs'), \
         patch('os.path.exists', return_value=True):

        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stderr = ""
        mock_run.return_value = mock_result

        with patch('os.listdir', return_value=['Documents', 'Library']):
            result = device_manager.mount_device()

            assert result[0] is not None, f"期望有挂载点，实际为{result[0]}"
            assert result[1] is None, f"期望无错误信息，实际为'{result[1]}'"
            assert device_manager.is_mounted == True, "期望is_mounted为True"
            print("✓ 成功挂载测试通过")

    print("\n" + "=" * 50)
    print("🎉 所有挂载验证测试通过！")

def test_parse_ifuse_error():
    """测试错误解析功能"""
    print("\n测试错误解析功能...")

    device_manager = DeviceManager()

    test_cases = [
        ("No device found, is it connected?", "设备未连接"),
        ("Device is locked", "设备被锁定或未信任此电脑，请在设备上选择\"信任\""),
        ("Bundle not found", "应用未找到，请确认应用已安装在设备上"),
        ("Permission denied", "权限不足，请检查用户权限或重新连接设备"),
        ("", "未知错误"),
    ]

    all_passed = True
    for error_input, expected in test_cases:
        result = device_manager._parse_ifuse_error(error_input)
        if result == expected:
            print(f"✓ '{error_input}' -> '{result}'")
        else:
            print(f"✗ '{error_input}' -> 期望'{expected}'，实际'{result}'")
            all_passed = False

    if all_passed:
        print("✓ 错误解析功能测试通过")
    else:
        print("✗ 错误解析功能测试失败")

    return all_passed

if __name__ == "__main__":
    try:
        test_mount_validation_with_mock()
        test_parse_ifuse_error()
        print("\n🎉 所有测试完成！")
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
