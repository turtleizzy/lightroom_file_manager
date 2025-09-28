# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.6.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QTreeView,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: #2b2b2b;\n"
"}\n"
"\n"
"QLabel {\n"
"    color: #ffffff;\n"
"    font-size: 12px;\n"
"}\n"
"\n"
"QPushButton {\n"
"    background-color: #404040;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 8px;\n"
"    padding: 12px 24px;\n"
"    font-size: 14px;\n"
"    min-height: 40px;\n"
"    min-width: 80px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #505050;\n"
"    border-color: #666666;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #303030;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #333333;\n"
"    color: #666666;\n"
"    border-color: #444444;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    background-color: #404040;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 6px;\n"
"    padding: 8px 12px;\n"
"    font-size: 12px;\n"
"    min-height: 32px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border-color: #007acc;\n"
"}\n"
"\n"
"QTreeView {\n"
"    background-color: #2b"
                        "2b2b;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 6px;\n"
"    font-size: 14px;\n"
"    min-height: 24px;\n"
"}\n"
"\n"
"QTreeView::item {\n"
"    padding: 8px;\n"
"    border-bottom: 1px solid #3a3a3a;\n"
"    min-height: 24px;\n"
"}\n"
"\n"
"QTreeView::item:selected {\n"
"    background-color: #404040;\n"
"}\n"
"\n"
"QTreeView::item:hover {\n"
"    background-color: #353535;\n"
"}\n"
"\n"
"QTreeView::branch {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"QTreeView::branch:has-siblings:!adjoins-item {\n"
"    border-image: none;\n"
"}\n"
"\n"
"QTreeView::branch:has-siblings:adjoins-item {\n"
"    border-image: none;\n"
"}\n"
"\n"
"QTreeView::branch:!has-children:!has-siblings:adjoins-item {\n"
"    border-image: none;\n"
"}\n"
"\n"
"QTreeView::branch:has-children:!has-siblings:closed,\n"
"QTreeView::branch:closed:has-children:has-siblings {\n"
"    border-image: none;\n"
"    image: none;\n"
"}\n"
"\n"
"QTreeView::branch:open:has-children:!has-sibl"
                        "ings,\n"
"QTreeView::branch:open:has-children:has-siblings {\n"
"    border-image: none;\n"
"    image: none;\n"
"}\n"
"\n"
"/* \u6eda\u52a8\u6761\u6837\u5f0f - \u589e\u5927\u5c3a\u5bf8\u4ee5\u63d0\u9ad8\u89e6\u6478\u5c4f\u53ef\u7528\u6027 */\n"
"QTreeView QScrollBar {\n"
"    width: 24px;\n"
"    background: #2b2b2b;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle {\n"
"    background: #555555;\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"    min-height: 40px;\n"
"    min-width: 24px;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:hover {\n"
"    background: #666666;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:pressed {\n"
"    background: #777777;\n"
"}\n"
"\n"
"QTreeView QScrollBar::add-line, QTreeView QScrollBar::sub-line {\n"
"    height: 0px;\n"
"    width: 0px;\n"
"    background: none;\n"
"    border: none;\n"
"}\n"
"\n"
"QTreeView QScrollBar::add-page, QTreeView QScrollBar::sub-page {\n"
"    background: none;\n"
"}\n"
"\n"
"QC"
                        "heckBox {\n"
"    color: #ffffff;\n"
"    spacing: 8px;\n"
"    font-size: 12px;\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 20px;\n"
"    height: 20px;\n"
"    border: 2px solid #555555;\n"
"    border-radius: 3px;\n"
"    background-color: #2b2b2b;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: #007acc;\n"
"    border-color: #007acc;\n"
"}\n"
"\n"
"QGroupBox {\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 6px;\n"
"    margin-top: 1ex;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    left: 10px;\n"
"    padding: 0 5px 0 5px;\n"
"    color: #ffffff;\n"
"    background-color: #2b2b2b;\n"
"}\n"
"\n"
"QLabel {\n"
"    color: #ffffff;\n"
"    font-size: 12px;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.topLayout = QHBoxLayout()
        self.topLayout.setObjectName(u"topLayout")
        self.sourceGroup = QGroupBox(self.centralwidget)
        self.sourceGroup.setObjectName(u"sourceGroup")
        self.sourceLayout = QVBoxLayout(self.sourceGroup)
        self.sourceLayout.setObjectName(u"sourceLayout")
        self.mountButton = QPushButton(self.sourceGroup)
        self.mountButton.setObjectName(u"mountButton")

        self.sourceLayout.addWidget(self.mountButton)

        self.sourcePathEdit = QLineEdit(self.sourceGroup)
        self.sourcePathEdit.setObjectName(u"sourcePathEdit")

        self.sourceLayout.addWidget(self.sourcePathEdit)


        self.topLayout.addWidget(self.sourceGroup)

        self.targetGroup = QGroupBox(self.centralwidget)
        self.targetGroup.setObjectName(u"targetGroup")
        self.targetLayout = QVBoxLayout(self.targetGroup)
        self.targetLayout.setObjectName(u"targetLayout")
        self.browseButton = QPushButton(self.targetGroup)
        self.browseButton.setObjectName(u"browseButton")

        self.targetLayout.addWidget(self.browseButton)

        self.targetPathEdit = QLineEdit(self.targetGroup)
        self.targetPathEdit.setObjectName(u"targetPathEdit")

        self.targetLayout.addWidget(self.targetPathEdit)


        self.topLayout.addWidget(self.targetGroup)


        self.verticalLayout.addLayout(self.topLayout)

        self.controlsLayout = QHBoxLayout()
        self.controlsLayout.setObjectName(u"controlsLayout")
        self.sourceFilterLabel = QLabel(self.centralwidget)
        self.sourceFilterLabel.setObjectName(u"sourceFilterLabel")

        self.controlsLayout.addWidget(self.sourceFilterLabel)

        self.sourceFilterEdit = QLineEdit(self.centralwidget)
        self.sourceFilterEdit.setObjectName(u"sourceFilterEdit")

        self.controlsLayout.addWidget(self.sourceFilterEdit)

        self.targetFilterLabel = QLabel(self.centralwidget)
        self.targetFilterLabel.setObjectName(u"targetFilterLabel")

        self.controlsLayout.addWidget(self.targetFilterLabel)

        self.targetFilterEdit = QLineEdit(self.centralwidget)
        self.targetFilterEdit.setObjectName(u"targetFilterEdit")

        self.controlsLayout.addWidget(self.targetFilterEdit)

        self.refreshButton = QPushButton(self.centralwidget)
        self.refreshButton.setObjectName(u"refreshButton")

        self.controlsLayout.addWidget(self.refreshButton)

        self.moveButton = QPushButton(self.centralwidget)
        self.moveButton.setObjectName(u"moveButton")
        self.moveButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #007acc;\n"
"    color: #ffffff;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    padding: 12px 24px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    min-height: 40px;\n"
"    min-width: 100px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #005a9e;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #004080;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #333333;\n"
"    color: #666666;\n"
"}")

        self.controlsLayout.addWidget(self.moveButton)


        self.verticalLayout.addLayout(self.controlsLayout)

        self.contentLayout = QHBoxLayout()
        self.contentLayout.setObjectName(u"contentLayout")
        self.sourceTreeGroup = QGroupBox(self.centralwidget)
        self.sourceTreeGroup.setObjectName(u"sourceTreeGroup")
        self.sourceTreeLayout = QVBoxLayout(self.sourceTreeGroup)
        self.sourceTreeLayout.setObjectName(u"sourceTreeLayout")
        self.sourceTree = QTreeView(self.sourceTreeGroup)
        self.sourceTree.setObjectName(u"sourceTree")
        self.sourceTree.setHeaderHidden(False)

        self.sourceTreeLayout.addWidget(self.sourceTree)


        self.contentLayout.addWidget(self.sourceTreeGroup)

        self.targetTreeGroup = QGroupBox(self.centralwidget)
        self.targetTreeGroup.setObjectName(u"targetTreeGroup")
        self.targetTreeLayout = QVBoxLayout(self.targetTreeGroup)
        self.targetTreeLayout.setObjectName(u"targetTreeLayout")
        self.targetTree = QTreeView(self.targetTreeGroup)
        self.targetTree.setObjectName(u"targetTree")
        self.targetTree.setHeaderHidden(False)

        self.targetTreeLayout.addWidget(self.targetTree)


        self.contentLayout.addWidget(self.targetTreeGroup)


        self.verticalLayout.addLayout(self.contentLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1200, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Lightroom File Manager - Lightroom Mobile\u6587\u4ef6\u540c\u6b65\u5668", None))
        self.sourceGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u6e90\u8bbe\u5907 (\u79fb\u52a8\u8bbe\u5907)", None))
        self.mountButton.setText(QCoreApplication.translate("MainWindow", u"\u6302\u8f7d\u79fb\u52a8\u8bbe\u5907", None))
        self.sourcePathEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u79fb\u52a8\u8bbe\u5907\u6302\u8f7d\u8def\u5f84", None))
        self.targetGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u76ee\u6807\u5b58\u50a8 (\u672c\u5730)", None))
        self.browseButton.setText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u76ee\u6807\u6587\u4ef6\u5939", None))
        self.targetPathEdit.setText(QCoreApplication.translate("MainWindow", u"/media", None))
        self.sourceFilterLabel.setText(QCoreApplication.translate("MainWindow", u"\u6e90\u7b5b\u9009:", None))
        self.sourceFilterEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7b5b\u9009\u6e90\u6587\u4ef6...", None))
        self.targetFilterLabel.setText(QCoreApplication.translate("MainWindow", u"\u76ee\u6807\u7b5b\u9009:", None))
        self.targetFilterEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7b5b\u9009\u76ee\u6807\u6587\u4ef6...", None))
        self.refreshButton.setText(QCoreApplication.translate("MainWindow", u"\u5237\u65b0", None))
        self.moveButton.setText(QCoreApplication.translate("MainWindow", u"\u79fb\u52a8\u9009\u4e2d\u9879", None))
        self.sourceTreeGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u6e90\u6587\u4ef6\u7ed3\u6784", None))
        self.targetTreeGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u76ee\u6807\u6587\u4ef6\u7ed3\u6784", None))
    # retranslateUi

