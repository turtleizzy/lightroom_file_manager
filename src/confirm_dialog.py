"""
确认对话框实现
"""

from PySide6.QtWidgets import QDialog, QTextEdit, QPushButton, QVBoxLayout, QHBoxLayout, QLabel
from PySide6.QtCore import Qt

from .ui_confirm_dialog import Ui_ConfirmDialog


class ConfirmDialog(QDialog):
    """确认对话框类"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_ConfirmDialog()
        self.ui.setupUi(self)

        # 连接信号
        self.ui.cancelButton.clicked.connect(self.reject)
        self.ui.confirmButton.clicked.connect(self.accept)

    def set_preview_text(self, text: str):
        """设置预览文本"""
        self.ui.previewText.setPlainText(text)
