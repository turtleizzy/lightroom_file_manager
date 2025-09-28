"""
主程序入口
"""

import sys
import os
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon

# 添加src目录到Python路径
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

from main_window import MainWindow


def main():
    """主函数"""
    # 创建Qt应用
    app = QApplication(sys.argv)

    # 设置应用信息
    app.setApplicationName("Lightroom File Manager")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Lightroom File Manager Project")

    # 设置应用图标（如果有的话）
    # app.setWindowIcon(QIcon("resources/icon.png"))

    # 创建主窗口
    window = MainWindow()

    # 显示窗口
    window.show()

    # 运行应用
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
