"""
文件系统操作模块
处理文件和目录的基本操作，包括挂载、扫描、移动等
"""

import os
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any, Union
from dataclasses import dataclass, field

try:
    from PySide6.QtCore import QThread, Signal
except ImportError:
    # 兼容性处理
    from PyQt5.QtCore import QThread, pyqtSignal as Signal


@dataclass
class FileInfo:
    """文件信息数据类"""
    path: str
    name: str
    size: int
    modified_time: datetime
    is_directory: bool
    children: List['FileInfo'] = field(default_factory=list)


class DeviceManager:
    """设备管理器，处理移动设备的挂载和卸载"""

    def __init__(self):
        self.mount_point: Optional[str] = None
        self.is_mounted: bool = False

    def mount_device(self, bundle_id: str = "com.adobe.lrmobile") -> Tuple[Optional[str], Optional[str]]:
        """
        挂载移动设备
        Args:
            bundle_id: 应用bundle ID，默认为Lightroom Mobile
        Returns:
            (挂载点路径, 错误信息)元组，成功时错误信息为None，失败时挂载点为None
        """
        try:
            # 创建临时挂载点
            timestamp = int(time.time())
            self.mount_point = f"/tmp/ifuse_mount_{timestamp}"

            # 创建挂载目录
            os.makedirs(self.mount_point, exist_ok=True)

            # 执行ifuse挂载命令
            cmd = ["ifuse", "--documents", bundle_id, self.mount_point]
            result = subprocess.run(cmd, capture_output=True, text=True, check=False)

            # 首先检查命令是否成功执行
            if result.returncode != 0:
                # 解析错误信息
                error_msg = self._parse_ifuse_error(result.stderr)
                print(f"Mount failed: {error_msg}")
                return None, error_msg

            # 即使returncode==0，也要验证挂载是否真的成功
            # 1. 检查stderr中是否有错误信息
            if result.stderr.strip():
                error_msg = self._parse_ifuse_error(result.stderr)
                if error_msg != "未知错误":  # 如果解析出具体错误
                    print(f"Mount failed: {error_msg}")
                    return None, error_msg

            # 2. 验证挂载点是否存在且可访问
            if not os.path.exists(self.mount_point):
                error_msg = "挂载点目录不存在，挂载可能失败"
                print(f"Mount failed: {error_msg}")
                return None, error_msg

            # 3. 尝试列出挂载点内容
            try:
                mount_contents = os.listdir(self.mount_point)
                if not mount_contents:
                    error_msg = "挂载点为空，设备可能未正确挂载"
                    print(f"Mount failed: {error_msg}")
                    return None, error_msg
            except (OSError, PermissionError) as e:
                error_msg = f"无法访问挂载点内容: {str(e)}"
                print(f"Mount failed: {error_msg}")
                return None, error_msg

            # 4. 检查是否有预期的文件结构（可选验证）
            # 这里可以检查是否存在Documents目录或其他预期内容
            has_documents = any(item for item in mount_contents if "Documents" in item or not item.startswith('.'))
            if not has_documents:
                print("Warning: 挂载点内容可能不完整")

            # 如果所有检查都通过，认为挂载成功
            self.is_mounted = True
            return self.mount_point, None

        except FileNotFoundError:
            error_msg = "ifuse命令未找到，请先安装ifuse: sudo apt install ifuse"
            print(f"Mount error: {error_msg}")
            return None, error_msg
        except PermissionError:
            error_msg = "权限不足，无法创建挂载目录，请检查用户权限"
            print(f"Mount error: {error_msg}")
            return None, error_msg
        except Exception as e:
            error_msg = f"挂载过程中发生未知错误: {str(e)}"
            print(f"Unexpected error during mount: {error_msg}")
            return None, error_msg

    def _parse_ifuse_error(self, stderr: str) -> str:
        """
        解析ifuse错误输出，返回用户友好的错误信息
        Args:
            stderr: ifuse的标准错误输出
        Returns:
            用户友好的错误信息
        """
        if not stderr:
            return "未知错误"

        stderr_lower = stderr.lower()

        # 设备未连接
        if "no device found" in stderr_lower and "connected" in stderr_lower:
            return "设备未连接"

        # 权限问题
        if ("permissions" in stderr_lower or "permission" in stderr_lower) and "usb" in stderr_lower:
            return "USB设备权限不足，请检查用户权限或重新连接设备"
        elif "permission" in stderr_lower or "denied" in stderr_lower:
            return "权限不足，请检查用户权限或重新连接设备"

        # 设备被锁定
        if "locked" in stderr_lower or "trust" in stderr_lower:
            return "设备被锁定或未信任此电脑，请在设备上选择\"信任\""

        # 应用不存在
        if "bundle" in stderr_lower and "not found" in stderr_lower:
            return "应用未找到，请确认应用已安装在设备上"

        # 挂载点被占用
        if "mount point" in stderr_lower and ("busy" in stderr_lower or "exists" in stderr_lower):
            return "挂载点被占用，请稍后重试"

        # 其他错误
        return f"挂载失败: {stderr.strip()}"

    def unmount_device(self) -> bool:
        """
        卸载移动设备
        Returns:
            是否卸载成功
        """
        if not self.is_mounted or not self.mount_point:
            return False

        try:
            # 执行卸载命令
            cmd = ["fusermount", "-u", self.mount_point]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)

            if result.returncode == 0:
                # 清理挂载点目录
                try:
                    os.rmdir(self.mount_point)
                except OSError:
                    pass  # 目录不为空或不存在，忽略错误

                self.is_mounted = False
                self.mount_point = None
                return True
            else:
                print(f"Unmount failed: {result.stderr}")
                return False

        except subprocess.CalledProcessError as e:
            print(f"Unmount error: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error during unmount: {e}")
            return False


class DirectoryScanner:
    """目录扫描器，扫描和分析目录结构"""

    def __init__(self):
        self.source_path: Optional[str] = None
        self.target_path: Optional[str] = None

    def set_source_path(self, path: str):
        """设置源目录路径"""
        self.source_path = path

    def set_target_path(self, path: str):
        """设置目标目录路径"""
        self.target_path = path

    def scan_directory(self, path: str) -> FileInfo:
        """
        扫描目录并返回文件信息树
        Args:
            path: 要扫描的目录路径
        Returns:
            FileInfo对象，包含完整的目录树信息
        """
        if not os.path.exists(path):
            raise FileNotFoundError(f"Path does not exist: {path}")

        path_obj = Path(path)

        # 获取文件基本信息
        stat = path_obj.stat()
        size = stat.st_size
        modified_time = datetime.fromtimestamp(stat.st_mtime)

        # 判断是否为目录
        is_directory = path_obj.is_dir()

        # 如果是目录，递归扫描子项
        children = []
        if is_directory:
            try:
                for child in sorted(path_obj.iterdir()):
                    # 过滤隐藏文件和系统文件
                    if not child.name.startswith('.'):
                        child_info = self.scan_directory(str(child))
                        children.append(child_info)
                        size += child_info.size  # 累加子目录大小
            except PermissionError:
                # 权限不足的目录，跳过
                pass

        return FileInfo(
            path=str(path_obj),
            name=path_obj.name,
            size=size,
            modified_time=modified_time,
            is_directory=is_directory,
            children=children
        )

    def find_originals_structure(self, root_path: str) -> Optional[FileInfo]:
        """
        在目录中查找Originals文件夹结构，适配新的路径格式：{随机uid}/Originals/年/年-月/年-月-日
        Args:
            root_path: 根目录路径
        Returns:
            Originals目录的FileInfo，如果找到的话
        """
        if not os.path.exists(root_path):
            return None

        try:
            # 首先列出根目录的内容，寻找可能的UID目录
            root_contents = os.listdir(root_path)

            # 过滤掉隐藏文件和系统文件，寻找可能是UID的目录
            potential_uid_dirs = []
            for item in root_contents:
                item_path = os.path.join(root_path, item)
                if os.path.isdir(item_path) and not item.startswith('.'):
                    # 检查这是否是一个合理的UID目录（通常是较长的字符串）
                    if len(item) > 10 and self._is_likely_uid(item):
                        potential_uid_dirs.append(item)

            # 如果没有找到可能的UID目录，直接尝试根目录下的Originals
            if not potential_uid_dirs:
                originals_path = os.path.join(root_path, "Originals")
                if os.path.exists(originals_path):
                    return self.scan_directory(originals_path)
                return None

            # 遍历可能的UID目录，寻找Originals
            for uid_dir in potential_uid_dirs:
                uid_path = os.path.join(root_path, uid_dir)
                originals_path = os.path.join(uid_path, "Originals")

                if os.path.exists(originals_path):
                    return self.scan_directory(originals_path)

            # 如果都没找到，返回None
            return None

        except (OSError, PermissionError):
            return None

    def _is_likely_uid(self, dirname: str) -> bool:
        """
        判断一个目录名是否可能是UID
        Args:
            dirname: 目录名
        Returns:
            是否可能是UID目录
        """
        # UID通常是较长的字符串，包含数字和字母
        if len(dirname) < 8:
            return False

        # 检查是否包含数字和字母的组合
        has_digit = any(c.isdigit() for c in dirname)
        has_letter = any(c.isalpha() for c in dirname)

        return has_digit and has_letter

    def get_comparison_data(self) -> Tuple[Optional[FileInfo], Optional[FileInfo]]:
        """
        获取源目录和目标目录的对比数据
        Returns:
            (源目录FileInfo, 目标目录FileInfo)的元组
        """
        source_info = None
        target_info = None

        if self.source_path:
            source_info = self.find_originals_structure(self.source_path)

        if self.target_path:
            target_info = self.find_originals_structure(self.target_path)

        return source_info, target_info

    def format_size(self, size_bytes: int) -> str:
        """格式化文件大小为人类可读格式"""
        if size_bytes == 0:
            return "0 B"

        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024.0 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1

        return f"{size_bytes:.1f} {size_names[i]}"

    def format_time(self, dt: datetime) -> str:
        """格式化时间为人类可读格式"""
        return dt.strftime("%Y-%m-%d %H:%M:%S")


class FileMover:
    """文件移动器和复制器，只处理文件，不处理文件夹"""

    def __init__(self):
        self.dry_run = False  # 是否为模拟运行

    def move_files(self, source_path: str, target_path: str, items: List[str], progress_callback=None) -> Dict[str, Any]:
        """
        移动文件，保持原始目录结构（只处理文件，不处理文件夹）
        Args:
            source_path: 源目录路径
            target_path: 目标目录路径
            items: 要移动的文件路径列表
            progress_callback: 进度回调函数
        Returns:
            操作结果字典
        """
        return self._transfer_files(source_path, target_path, items, operation="move", progress_callback=progress_callback)

    def copy_files(self, source_path: str, target_path: str, items: List[str], progress_callback=None) -> Dict[str, Any]:
        """
        复制文件，保持原始目录结构（只处理文件，不处理文件夹）
        Args:
            source_path: 源目录路径
            target_path: 目标目录路径
            items: 要复制的文件路径列表
            progress_callback: 进度回调函数
        Returns:
            操作结果字典
        """
        return self._transfer_files(source_path, target_path, items, operation="copy", progress_callback=progress_callback)

    def _transfer_files(self, source_path: str, target_path: str, items: List[str], operation: str = "move", progress_callback=None) -> Dict[str, Any]:
        """
        通用文件传输方法，只处理文件，不处理文件夹
        Args:
            source_path: 源目录路径
            target_path: 目标目录路径
            items: 要传输的文件路径列表
            operation: 操作类型 ("move" 或 "copy")
            progress_callback: 进度回调函数 (current, total, current_file)
        Returns:
            操作结果字典
        """
        results = {
            'success': [],
            'failed': [],
            'errors': []
        }

        total_items = len(items)
        for i, item in enumerate(items):
            # 构建源文件路径
            source_item = os.path.join(source_path, item)

            try:
                if os.path.exists(source_item):
                    # 只处理文件，不处理文件夹
                    if os.path.isdir(source_item):
                        results['failed'].append(f"Skipped directory: {item}")
                        if progress_callback:
                            progress_callback(i + 1, total_items, item)
                        continue

                    # 计算相对路径（用于保持目录结构）
                    relative_path = self._get_relative_path(source_path, item)

                    # 构建目标文件路径
                    target_item = os.path.join(target_path, relative_path)

                    if self.dry_run:
                        if operation == "move":
                            results['success'].append(f"Would move: {source_item} -> {target_item}")
                        else:
                            results['success'].append(f"Would copy: {source_item} -> {target_item}")
                    else:
                        # 确保目标目录存在
                        os.makedirs(os.path.dirname(target_item), exist_ok=True)

                        if operation == "move":
                            shutil.move(source_item, target_item)
                            results['success'].append(f"Moved: {item}")
                        else:  # copy
                            shutil.copy2(source_item, target_item)
                            results['success'].append(f"Copied: {item}")

                else:
                    results['failed'].append(f"Source not found: {item}")

                # 发送进度更新
                if progress_callback:
                    progress_callback(i + 1, total_items, item)

            except Exception as e:
                error_msg = f"Failed to {operation} {item}: {str(e)}"
                results['errors'].append(error_msg)

                # 发送进度更新
                if progress_callback:
                    progress_callback(i + 1, total_items, item)

        return results

    def _get_relative_path(self, base_path: str, item_path: str) -> str:
        """
        计算相对于base_path的相对路径
        Args:
            base_path: 基准路径
            item_path: 项目路径
        Returns:
            相对路径
        """
        try:
            # 将路径转换为绝对路径进行比较
            base_abs = os.path.abspath(base_path)
            item_abs = os.path.abspath(item_path)

            # 计算相对路径
            relative = os.path.relpath(item_abs, base_abs)
            return relative
        except Exception:
            # 如果计算相对路径失败，返回原始路径
            return item_path

    def preview_transfer(self, source_path: str, target_path: str, items: List[str], operation: str = "move") -> Dict[str, Any]:
        """
        预览传输操作
        Args:
            source_path: 源目录路径
            target_path: 目标目录路径
            items: 要传输的文件/目录名称列表
            operation: 操作类型 ("move" 或 "copy")
        Returns:
            预览结果字典
        """
        old_dry_run = self.dry_run
        self.dry_run = True
        try:
            return self._transfer_files(source_path, target_path, items, operation)
        finally:
            self.dry_run = old_dry_run

    def preview_move(self, source_path: str, target_path: str, items: List[str]) -> Dict[str, Any]:
        """
        预览移动操作
        Args:
            source_path: 源目录路径
            target_path: 目标目录路径
            items: 要移动的文件/目录名称列表
        Returns:
            预览结果字典
        """
        old_dry_run = self.dry_run
        self.dry_run = True
        try:
            return self.move_files(source_path, target_path, items)
        finally:
            self.dry_run = old_dry_run


class AsyncFileWorker(QThread):
    """异步文件操作工作线程"""

    # 进度信号：(当前进度, 总进度, 当前文件名)
    progress_updated = Signal(int, int, str)
    # 完成信号：(结果字典)
    finished = Signal(dict)
    # 错误信号：(错误信息)
    error = Signal(str)

    def __init__(self):
        super().__init__()
        self.file_mover = FileMover()
        self.source_path = ""
        self.target_path = ""
        self.items = []
        self.operation = "move"  # "move" 或 "copy"
        self._is_stopped = False

    def set_operation(self, source_path: str, target_path: str, items: List[str], operation: str):
        """设置操作参数"""
        self.source_path = source_path
        self.target_path = target_path
        self.items = items
        self.operation = operation

    def stop(self):
        """停止操作"""
        self._is_stopped = True

    def run(self):
        """执行异步操作"""
        try:
            self._is_stopped = False

            # 进度回调函数
            def progress_callback(current, total, current_file):
                if self._is_stopped:
                    return
                self.progress_updated.emit(current, total, current_file)

            results = {'success': [], 'failed': [], 'errors': []}

            # 执行文件操作
            if self.operation == "move":
                result = self.file_mover.move_files(self.source_path, self.target_path, self.items, progress_callback)
                results['success'].extend(result['success'])
                results['failed'].extend(result['failed'])
                results['errors'].extend(result['errors'])
            elif self.operation == "copy":
                result = self.file_mover.copy_files(self.source_path, self.target_path, self.items, progress_callback)
                results['success'].extend(result['success'])
                results['failed'].extend(result['failed'])
                results['errors'].extend(result['errors'])
            elif self.operation == "move_combined":
                # 处理从两个方向的移动操作
                if self.items:
                    # 前半部分是从源到目标
                    source_items = self.items[:len(self.items)//2]
                    target_items = self.items[len(self.items)//2:]

                    # 移动源设备项目到本地
                    if source_items:
                        result = self.file_mover.move_files(self.source_path, self.target_path, source_items, progress_callback)
                        results['success'].extend(result['success'])
                        results['failed'].extend(result['failed'])
                        results['errors'].extend(result['errors'])

                    # 移动本地项目到源设备
                    if target_items:
                        result = self.file_mover.move_files(self.target_path, self.source_path, target_items, progress_callback)
                        results['success'].extend(result['success'])
                        results['failed'].extend(result['failed'])
                        results['errors'].extend(result['errors'])
            elif self.operation == "copy_combined":
                # 处理从两个方向的复制操作
                if self.items:
                    # 前半部分是从源到目标
                    source_items = self.items[:len(self.items)//2]
                    target_items = self.items[len(self.items)//2:]

                    # 复制源设备项目到本地
                    if source_items:
                        result = self.file_mover.copy_files(self.source_path, self.target_path, source_items, progress_callback)
                        results['success'].extend(result['success'])
                        results['failed'].extend(result['failed'])
                        results['errors'].extend(result['errors'])

                    # 复制本地项目到源设备
                    if target_items:
                        result = self.file_mover.copy_files(self.target_path, self.source_path, target_items, progress_callback)
                        results['success'].extend(result['success'])
                        results['failed'].extend(result['failed'])
                        results['errors'].extend(result['errors'])

            # 检查是否被停止
            if self._is_stopped:
                return

            # 发送完成信号
            self.finished.emit(results)

        except Exception as e:
            self.error.emit(str(e))
