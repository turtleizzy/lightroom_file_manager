"""
主窗口实现
"""

import os
import sys
from typing import List, Optional, Dict, Any
from pathlib import Path

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTreeView,
    QTreeWidgetItem, QHeaderView, QCheckBox, QLineEdit, QPushButton,
    QFileDialog, QMessageBox, QGroupBox, QLabel, QSplitter, QAbstractItemView
)
from PySide6.QtCore import Qt, QTimer, Signal, QObject, QSortFilterProxyModel, QModelIndex, QRect, QEvent
from PySide6.QtGui import QFont, QIcon, QStandardItemModel, QStandardItem

from ui_main_window import Ui_MainWindow
from filesystem import DeviceManager, DirectoryScanner, FileMover, FileInfo, AsyncFileWorker


class MainWindow(QMainWindow):
    """主窗口类"""

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 初始化组件
        self.device_manager = DeviceManager()
        self.directory_scanner = DirectoryScanner()
        self.file_mover = FileMover()
        self.async_worker = AsyncFileWorker()

        # 初始化进度对话框
        self._init_progress_dialog()

        # 初始化模型
        self.source_model = QStandardItemModel()
        self.target_model = QStandardItemModel()
        self.source_filter_model = QSortFilterProxyModel()
        self.target_filter_model = QSortFilterProxyModel()

        # 初始化状态
        self.source_tree_root: Optional[FileInfo] = None
        self.target_tree_root: Optional[FileInfo] = None

        # 拖拽滚动相关状态
        self._drag_start_pos = None
        self._is_drag_scrolling = False
        self._drag_scroll_threshold = 10  # 拖拽阈值，超过这个距离才认为是拖拽

        # 连接信号
        self._connect_signals()

        # 连接异步工作器信号
        self._connect_async_signals()

        # 设置界面
        self._setup_ui()

    def _init_progress_dialog(self):
        """初始化进度对话框"""
        from PySide6.QtWidgets import QProgressDialog
        self.progress_dialog = QProgressDialog("准备中...", "取消", 0, 100, self)
        self.progress_dialog.setWindowTitle("文件操作进度")
        self.progress_dialog.setWindowModality(Qt.WindowModal)
        self.progress_dialog.setAutoReset(True)
        self.progress_dialog.setAutoClose(True)
        self.progress_dialog.canceled.connect(self._on_progress_canceled)

    def _connect_async_signals(self):
        """连接异步工作器信号"""
        self.async_worker.finished.connect(self._on_async_finished)
        self.async_worker.error.connect(self._on_async_error)
        self.async_worker.progress_updated.connect(self._on_progress_updated)

        # 启动时检查设备状态
        self._update_mount_button_state()

    def _on_async_finished(self, results: Dict[str, Any]):
        """异步操作完成处理"""
        # 隐藏进度对话框
        self.progress_dialog.hide()

        # 显示结果 - 由于现在是单线程执行，始终显示移动结果
        self._show_move_results(results)
        self._refresh_trees()

    def _on_async_error(self, error_msg: str):
        """异步操作错误处理"""
        # 隐藏进度对话框
        self.progress_dialog.hide()

        QMessageBox.critical(self, "操作失败", f"文件操作时发生错误：{error_msg}")

    def _on_progress_updated(self, current: int, total: int, current_file: str):
        """进度更新处理"""
        self.progress_dialog.setValue(current)
        if current_file:
            # 只显示文件名，不显示完整路径
            file_name = os.path.basename(current_file)
            self.progress_dialog.setLabelText(f"正在处理: {file_name}")

    def _on_progress_canceled(self):
        """进度对话框取消按钮被点击"""
        self.async_worker.stop()

    def _connect_signals(self):
        """连接所有信号和槽"""
        # 挂载按钮
        self.ui.mountButton.clicked.connect(self._on_mount_button_clicked)

        # 浏览按钮
        self.ui.browseButton.clicked.connect(self._on_browse_button_clicked)

        # 刷新按钮
        self.ui.refreshButton.clicked.connect(self._on_refresh_button_clicked)

        # 移动按钮
        self.ui.moveButton.clicked.connect(self._on_move_button_clicked)

        # 筛选输入框
        self.ui.sourceFilterEdit.textChanged.connect(self._on_source_filter_text_changed)
        self.ui.targetFilterEdit.textChanged.connect(self._on_target_filter_text_changed)

    def _setup_ui(self):
        """设置界面"""
        # 设置源TreeView
        self._setup_tree_view(self.ui.sourceTree, self.source_model, self.source_filter_model)

        # 设置目标TreeView
        self._setup_tree_view(self.ui.targetTree, self.target_model, self.target_filter_model)

        # 设置默认目标路径
        self.ui.targetPathEdit.setText("/media")

        # 设置窗口标题
        self.setWindowTitle("Lightroom File Manager - Lightroom Mobile文件同步器")

    def _setup_tree_view(self, tree_view, model, filter_model):
        """设置TreeView和相关模型"""
        # 设置列标题
        model.setHorizontalHeaderLabels(["名称", "大小", "修改时间", "选择"])

        # 设置模型
        filter_model.setSourceModel(model)
        filter_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        filter_model.setFilterKeyColumn(0)  # 在名称列中筛选
        filter_model.setRecursiveFilteringEnabled(True)  # 启用递归筛选
        tree_view.setModel(filter_model)

        # 设置列宽策略
        tree_view.header().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        tree_view.header().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        tree_view.header().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        tree_view.header().setSectionResizeMode(3, QHeaderView.Fixed)
        tree_view.setColumnWidth(3, 50)  # 选择列宽度

        # 设置选择模式，支持多选
        tree_view.setSelectionMode(QAbstractItemView.ExtendedSelection)
        tree_view.setSelectionBehavior(QAbstractItemView.SelectRows)

        # 设置滚动策略，优化触摸屏滚动体验
        tree_view.setVerticalScrollMode(QAbstractItemView.ScrollPerPixel)
        tree_view.setHorizontalScrollMode(QAbstractItemView.ScrollPerPixel)

        # 启用鼠标跟踪以支持拖拽滚动
        tree_view.setMouseTracking(True)

        # 设置展开状态
        tree_view.expandAll()

        # 连接checkbox状态变化信号
        model.itemChanged.connect(self._on_item_changed)

        # 连接TreeView点击信号
        tree_view.clicked.connect(self._on_tree_item_clicked)

        # 安装事件过滤器以支持拖拽滚动
        tree_view.viewport().installEventFilter(self)

    def _on_item_changed(self, item: QStandardItem):
        """处理模型项目变化，特别是checkbox状态变化"""
        # 只处理checkbox列（第3列）的变化
        if item.column() != 3:
            return

        # 获取文件信息
        file_info = item.data(Qt.UserRole)
        if not file_info:
            return
        # 获取新的checkbox状态
        new_state = item.checkState()

        # 应用级联选择逻辑
        self._apply_cascade_selection(item, new_state)

    def _apply_cascade_selection(self, item: QStandardItem, state: Qt.CheckState):
        """应用级联选择逻辑到项目及其子项"""
        model = item.model()
        # 设置当前项目的状态
        item.setCheckState(state)
        row_item = item.data(Qt.UserRole + 1)

        # 获取文件信息来判断是否有子项
        if row_item.rowCount() > 0:
            # 如果当前项目有子项，则递归设置所有子项的checkstate
            parent_index = model.indexFromItem(row_item)
            for row in range(row_item.rowCount()):
                checkbox_item = model.itemFromIndex(model.index(row, 3, parent_index))
                if checkbox_item and checkbox_item.isCheckable():
                    checkbox_item.setCheckState(state)

    def _on_mount_button_clicked(self):
        """挂载按钮点击处理"""
        if not self.device_manager.is_mounted:
            # 执行挂载
            mount_point, error_msg = self.device_manager.mount_device()
            if mount_point:
                self.ui.sourcePathEdit.setText(mount_point)
                self.directory_scanner.set_source_path(mount_point)
                self.ui.mountButton.setText("卸载移动设备")
                self._show_status_message("移动设备挂载成功", 3000)
                self._refresh_trees()
            else:
                # 显示具体的错误信息
                error_title = "挂载失败"
                if error_msg:
                    QMessageBox.warning(self, error_title, error_msg)
                else:
                    QMessageBox.warning(self, error_title, "无法挂载移动设备，请检查设备连接和权限。")
        else:
            # 执行卸载
            if self.device_manager.unmount_device():
                self.ui.sourcePathEdit.clear()
                self.directory_scanner.set_source_path(None)
                self.ui.mountButton.setText("挂载移动设备")
                self._show_status_message("移动设备卸载成功", 3000)
                self._refresh_trees()
            else:
                QMessageBox.warning(self, "卸载失败", "无法卸载移动设备。")
        print(self.device_manager.mount_point, os.path.isdir(self.device_manager.mount_point))

    def _on_browse_button_clicked(self):
        """浏览按钮点击处理"""
        current_path = self.ui.targetPathEdit.text()
        if not os.path.exists(current_path):
            current_path = "/media"

        selected_path = QFileDialog.getExistingDirectory(
            self, "选择目标文件夹", current_path
        )

        if selected_path:
            self.ui.targetPathEdit.setText(selected_path)
            self.directory_scanner.set_target_path(selected_path)
            self._refresh_trees()

    def _on_refresh_button_clicked(self):
        """刷新按钮点击处理"""
        self._refresh_trees()

    def _on_move_button_clicked(self):
        """移动按钮点击处理"""
        # 获取选中的项目
        selected_items = self._get_selected_items()
        if not selected_items:
            QMessageBox.information(self, "无选择", "请先选择要移动的文件或文件夹。")
            return

        # 确定移动方向
        source_items = []
        target_items = []

        # 获取所有源项目和目标项目的路径集合
        all_source_paths = set()
        all_target_paths = set()

        for item in self._get_source_items():
            all_source_paths.add(item.path)

        for item in self._get_target_items():
            all_target_paths.add(item.path)

        for item in selected_items:
            if item.path in all_source_paths:
                source_items.append(item.path)
            elif item.path in all_target_paths:
                target_items.append(item.path)

        if not source_items and not target_items:
            QMessageBox.information(self, "无项目", "没有找到有效的移动项目。")
            return

        # 显示确认对话框
        from confirm_dialog import ConfirmDialog
        dialog = ConfirmDialog(self)

        # 准备预览信息
        preview_text = "将执行以下移动操作：\n\n"

        if source_items:
            source_path = self.directory_scanner.source_path
            preview_text += "从源设备移动到本地：\n"
            for item in source_items:
                # 显示相对路径，相对于源路径
                rel_path = os.path.relpath(item, source_path)
                preview_text += f"  {rel_path}\n"

        if target_items:
            if source_items:
                preview_text += "\n"
            source_path = self.directory_scanner.target_path
            preview_text += "从本地移动到源设备：\n"
            for item in target_items:
                # 显示相对路径，相对于源路径
                rel_path = os.path.relpath(item, source_path)
                preview_text += f"  {rel_path}\n"

        dialog.set_preview_text(preview_text)

        if dialog.exec() == dialog.DialogCode.Accepted:
            self._execute_move(source_items, target_items)

    def _on_source_filter_text_changed(self, text):
        """源筛选文本改变处理"""
        self.source_filter_model.setFilterFixedString(text)
        # 强制刷新显示
        self.ui.sourceTree.viewport().update()

    def _on_target_filter_text_changed(self, text):
        """目标筛选文本改变处理"""
        self.target_filter_model.setFilterFixedString(text)
        # 强制刷新显示
        self.ui.targetTree.viewport().update()

    def _refresh_trees(self):
        """刷新树形结构"""
        try:
            # 获取对比数据
            source_info, target_info = self.directory_scanner.get_comparison_data()

            # 更新源树
            self._update_model(self.source_model, source_info)

            # 更新目标树
            self._update_model(self.target_model, target_info)

            # 更新状态
            source_count = self._count_items(source_info)
            target_count = self._count_items(target_info)

            self._show_status_message(
                f"刷新完成 - 源: {source_count} 项, 目标: {target_count} 项", 2000
            )

        except Exception as e:
            QMessageBox.warning(self, "刷新失败", f"无法扫描目录：{str(e)}")

    def _update_model(self, model: QStandardItemModel, root_info: Optional[FileInfo]):
        """更新模型数据"""
        model.removeRows(0, model.rowCount())

        if not root_info:
            return

        # 创建根节点（一行包含多个列）
        root_items = self._create_standard_item_row(root_info)
        model.invisibleRootItem().appendRow(root_items)

        # 递归添加子项
        self._populate_model(model, root_items[0], root_info)

    def _create_standard_item_row(self, file_info: FileInfo) -> List[QStandardItem]:
        """创建一行QStandardItem"""
        # 名称列
        name_item = QStandardItem(file_info.name)

        # 大小列
        size_text = self._format_size(file_info.size)
        size_item = QStandardItem(size_text)

        # 修改时间列
        time_item = QStandardItem(file_info.modified_time.strftime("%Y-%m-%d %H:%M"))

        # 选择列（复选框）
        checkbox_item = QStandardItem()
        checkbox_item.setCheckable(True)
        checkbox_item.setData(file_info, Qt.UserRole)  # 存储文件信息
        checkbox_item.setData(name_item, Qt.UserRole + 1)
        # 设置字体
        font = QFont()
        if file_info.is_directory:
            font.setBold(True)
        for item in [name_item, size_item, time_item, checkbox_item]:
            item.setFont(font)

        return [name_item, size_item, time_item, checkbox_item]

    def _populate_model(self, model: QStandardItemModel, parent_item: QStandardItem, parent_info: FileInfo):
        """递归填充模型"""
        for child_info in parent_info.children:
            # 创建子项行
            child_items = self._create_standard_item_row(child_info)
            parent_item.appendRow(child_items)

            # 递归处理子目录
            if child_info.is_directory and child_info.children:
                self._populate_model(model, child_items[0], child_info)


    def _update_mount_button_state(self):
        """更新挂载按钮状态"""
        # 这里可以添加检查设备状态的逻辑
        pass

    def _get_selected_items(self) -> List[FileInfo]:
        """获取所有选中的项目"""
        selected_items = []

        def collect_selected_items(model, parent_index):
            for row in range(model.rowCount(parent_index)):
                index = model.index(row, 3, parent_index)  # 选择列是第3列
                item = model.itemFromIndex(index)
                if item and item.checkState() == Qt.Checked:
                    file_info = item.data(Qt.UserRole)
                    if file_info:
                        selected_items.append(file_info)

                # 递归检查子项
                child_index = model.index(row, 0, parent_index)
                collect_selected_items(model, child_index)

        # 检查源模型
        collect_selected_items(self.source_model, QModelIndex())

        # 检查目标模型
        collect_selected_items(self.target_model, QModelIndex())

        return selected_items

    def _get_source_items(self) -> List[FileInfo]:
        """获取源树中的项目"""
        items = []

        def collect_items(model, parent_index):
            for row in range(model.rowCount(parent_index)):
                index = model.index(row, 3, parent_index)  # 选择列是第3列
                item = model.itemFromIndex(index)
                file_info = item.data(Qt.UserRole)
                if file_info:
                    items.append(file_info)

                # 递归检查子项
                child_index = model.index(row, 0, parent_index)
                collect_items(model, child_index)

        collect_items(self.source_model, QModelIndex())
        return items

    def _get_target_items(self) -> List[FileInfo]:
        """获取目标树中的项目"""
        items = []

        def collect_items(model, parent_index):
            for row in range(model.rowCount(parent_index)):
                index = model.index(row, 3, parent_index)  # 选择列是第3列
                item = model.itemFromIndex(index)
                file_info = item.data(Qt.UserRole)
                if file_info:
                    items.append(file_info)

                # 递归检查子项
                child_index = model.index(row, 0, parent_index)
                collect_items(model, child_index)

        collect_items(self.target_model, QModelIndex())
        return items

    def _count_items(self, root_info: Optional[FileInfo]) -> int:
        """计算项目数量"""
        if not root_info:
            return 0

        count = 1  # 根节点
        for child in root_info.children:
            if child.is_directory:
                count += self._count_items_recursive(child)
            else:
                count += 1

        return count

    def _count_items_recursive(self, info: FileInfo) -> int:
        """递归计算项目数量"""
        count = 1
        for child in info.children:
            if child.is_directory:
                count += self._count_items_recursive(child)
            else:
                count += 1
        return count


    def _execute_move(self, source_items: List[str], target_items: List[str]):
        """执行异步移动操作"""
        try:
            # 合并所有要移动的项目
            all_items = source_items + target_items
            if not all_items:
                return

            # 显示进度对话框
            self.progress_dialog.setLabelText("正在移动文件...")
            self.progress_dialog.setRange(0, len(all_items))
            self.progress_dialog.setValue(0)
            self.progress_dialog.show()

            # 连接取消按钮
            self.progress_dialog.canceled.connect(self._on_progress_canceled)

            # 执行异步移动操作 - 合并所有操作到一个线程中
            # combined_items = source_items + target_items
            # self.async_worker.set_operation(
            #     self.directory_scanner.source_path,
            #     self.directory_scanner.target_path,
            #     combined_items,
            #     "move_combined"
            # )
            if len(source_items) > 0:
                self.async_worker.set_operation(
                    self.directory_scanner.source_path,
                    self.directory_scanner.target_path,
                    source_items,
                    "move"
                )
            if len(target_items) > 0:
                self.async_worker.set_operation(
                    self.directory_scanner.target_path,
                    self.directory_scanner.source_path,
                    target_items,
                    "copy"
                )
            self.async_worker.start()

        except Exception as e:
            self.progress_dialog.hide()
            QMessageBox.critical(self, "移动失败", f"执行移动时发生错误：{str(e)}")

    def _execute_copy(self, source_items: List[str], target_items: List[str]):
        """执行异步复制操作"""
        try:
            # 合并所有要复制的项目
            all_items = source_items + target_items
            if not all_items:
                return

            # 显示进度对话框
            self.progress_dialog.setLabelText("正在复制文件...")
            self.progress_dialog.setRange(0, len(all_items))
            self.progress_dialog.setValue(0)
            self.progress_dialog.show()

            # 连接取消按钮
            self.progress_dialog.canceled.connect(self._on_progress_canceled)

            # 执行异步复制操作 - 合并所有操作到一个线程中
            combined_items = source_items + target_items
            self.async_worker.set_operation(
                self.directory_scanner.source_path,
                self.directory_scanner.target_path,
                combined_items,
                "copy_combined"
            )
            self.async_worker.start()

        except Exception as e:
            self.progress_dialog.hide()
            QMessageBox.critical(self, "复制失败", f"执行复制时发生错误：{str(e)}")

    def _show_move_results(self, results: Dict[str, Any]):
        """显示移动结果"""
        message = "移动操作完成：\n\n"

        if results['success']:
            message += f"成功: {len(results['success'])} 项\n"

        if results['failed']:
            message += f"失败: {len(results['failed'])} 项\n"
            message += "\n".join(results['failed'])

        if results['errors']:
            message += f"错误: {len(results['errors'])} 项\n"
            message += "\n".join(results['errors'])

        if not results['success'] and not results['failed'] and not results['errors']:
            message += "没有项目被移动。\n"

        QMessageBox.information(self, "移动结果", message)

    def _format_size(self, size_bytes: int) -> str:
        """格式化文件大小"""
        if size_bytes == 0:
            return "0 B"

        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024.0 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1

        return f"{size_bytes:.1f} {size_names[i]}"

    def _show_status_message(self, message: str, timeout: int = 0):
        """显示状态栏消息"""
        self.statusBar().showMessage(message, timeout)

    def _on_tree_item_clicked(self, index: QModelIndex):
        """处理TreeView项目点击事件"""
        # 获取点击的模型（代理模型）
        proxy_model = index.model()
        if not proxy_model:
            return

        # 获取源模型中的索引和项目
        source_index = proxy_model.mapToSource(index)

        # 从代理模型获取数据，而不是直接获取item
        # 获取点击的列
        column = index.column()

        if column == 0:  # 第一列（名称列）
            # 获取对应的TreeView（通过sender()）
            tree_view = self.sender()
            if tree_view:
                # 展开或收起项目
                if tree_view.isExpanded(index):
                    tree_view.collapse(index)
                else:
                    tree_view.expand(index)

        elif column == 3:  # 第三列（选择列）
            # 获取源模型来访问item（因为checkbox状态需要通过item设置）

            source_model = proxy_model.sourceModel()
            if source_model:
                source_item = source_model.itemFromIndex(source_index)
                if source_item and source_item.isCheckable():
                    current_state = source_item.checkState()
                    new_state = Qt.Unchecked if current_state == Qt.Checked else Qt.Checked
                    source_item.setCheckState(new_state)

                    # 应用级联选择逻辑
                    self._apply_cascade_selection(source_item, new_state)


    def eventFilter(self, obj, event):
        """事件过滤器，处理TreeView的鼠标事件"""
        if not isinstance(obj.parent(), QTreeView):
            return super().eventFilter(obj, event)

        tree_view = obj.parent()

        if event.type() == event.Type.MouseButtonPress:
            if event.button() == Qt.LeftButton:
                # 记录按下位置
                self._drag_start_pos = event.pos()
                return False  # 让TreeView正常处理点击事件

        elif event.type() == event.Type.MouseMove:
            if event.buttons() & Qt.LeftButton and self._drag_start_pos is not None:
                # 计算移动距离
                distance = (event.pos() - self._drag_start_pos).manhattanLength()
                if distance > self._drag_scroll_threshold and not self._is_drag_scrolling:
                    # 开始拖拽滚动
                    self._is_drag_scrolling = True
                    return True  # 拦截事件，开始处理拖拽滚动

                elif self._is_drag_scrolling:
                    # 处理拖拽滚动
                    self._handle_drag_scroll(tree_view, event.pos())
                    return True  # 拦截事件，继续处理拖拽滚动

        elif event.type() == event.Type.MouseButtonRelease:
            if event.button() == Qt.LeftButton:
                # 结束拖拽滚动
                self._drag_start_pos = None
                self._is_drag_scrolling = False
                return False  # 让TreeView正常处理释放事件

        return super().eventFilter(obj, event)

    def _handle_drag_scroll(self, tree_view, current_pos):
        """处理拖拽滚动"""
        if self._drag_start_pos is None:
            return

        # 计算移动距离
        delta = current_pos - self._drag_start_pos

        # 根据移动方向和距离计算滚动量
        scroll_delta = delta / 2  # 降低灵敏度

        # 获取当前的滚动位置
        h_scrollbar = tree_view.horizontalScrollBar()
        v_scrollbar = tree_view.verticalScrollBar()

        # 计算新的滚动位置
        new_h_value = h_scrollbar.value() - int(scroll_delta.x())
        new_v_value = v_scrollbar.value() - int(scroll_delta.y())

        # 应用滚动（限制在有效范围内）
        h_scrollbar.setValue(max(0, min(new_h_value, h_scrollbar.maximum())))
        v_scrollbar.setValue(max(0, min(new_v_value, v_scrollbar.maximum())))

        # 更新起始位置，为下次移动做准备
        self._drag_start_pos = current_pos

    def closeEvent(self, event: QEvent) -> None:
        """窗口关闭事件处理，自动卸载设备"""
        try:
            # 检查设备是否已挂载
            if hasattr(self, 'device_manager') and self.device_manager.is_mounted:
                print("正在退出，自动卸载移动设备...")
                # 尝试卸载设备
                if not self.device_manager.unmount_device():
                    print("警告：自动卸载设备失败")
                else:
                    print("✅ 设备已自动卸载")
        except Exception as e:
            print(f"自动卸载设备时发生错误: {str(e)}")
        finally:
            # 继续正常的关闭流程
            event.accept()
