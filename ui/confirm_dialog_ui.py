# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'confirm_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_ConfirmDialog(object):
    def setupUi(self, ConfirmDialog):
        if not ConfirmDialog.objectName():
            ConfirmDialog.setObjectName(u"ConfirmDialog")
        ConfirmDialog.resize(500, 300)
        ConfirmDialog.setStyleSheet(u"QDialog {\n"
"    background-color: #2b2b2b;\n"
"}\n"
"\n"
"QLabel {\n"
"    color: #ffffff;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QTextEdit {\n"
"    background-color: #404040;\n"
"    color: #ffffff;\n"
"    border: 1px solid #555555;\n"
"    border-radius: 6px;\n"
"    font-family: \"Consolas\", \"Monaco\", monospace;\n"
"    font-size: 11px;\n"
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
"QPushButton#confirmButton {\n"
"    background-color: #007acc;\n"
"    border-color: #007acc;\n"
"}\n"
"\n"
"QPushButton#confirmButton:hover {\n"
"    background-color: #005a9e;\n"
"}\n"
"\n"
"QPushButton#confirmButton:pressed {\n"
""
                        "    background-color: #004080;\n"
"}")
        self.verticalLayout = QVBoxLayout(ConfirmDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.messageLabel = QLabel(ConfirmDialog)
        self.messageLabel.setObjectName(u"messageLabel")
        self.messageLabel.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.messageLabel)

        self.previewText = QTextEdit(ConfirmDialog)
        self.previewText.setObjectName(u"previewText")
        self.previewText.setMaximumHeight(150)

        self.verticalLayout.addWidget(self.previewText)

        self.buttonLayout = QHBoxLayout()
        self.buttonLayout.setObjectName(u"buttonLayout")
        self.leftSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonLayout.addItem(self.leftSpacer)

        self.cancelButton = QPushButton(ConfirmDialog)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonLayout.addWidget(self.cancelButton)

        self.confirmButton = QPushButton(ConfirmDialog)
        self.confirmButton.setObjectName(u"confirmButton")

        self.buttonLayout.addWidget(self.confirmButton)


        self.verticalLayout.addLayout(self.buttonLayout)


        self.retranslateUi(ConfirmDialog)
        self.cancelButton.clicked.connect(ConfirmDialog.reject)
        self.confirmButton.clicked.connect(ConfirmDialog.accept)

        QMetaObject.connectSlotsByName(ConfirmDialog)
    # setupUi

    def retranslateUi(self, ConfirmDialog):
        ConfirmDialog.setWindowTitle(QCoreApplication.translate("ConfirmDialog", u"\u786e\u8ba4\u79fb\u52a8\u64cd\u4f5c", None))
        self.messageLabel.setText(QCoreApplication.translate("ConfirmDialog", u"\u786e\u8ba4\u8981\u6267\u884c\u4ee5\u4e0b\u79fb\u52a8\u64cd\u4f5c\u5417\uff1f", None))
        self.cancelButton.setText(QCoreApplication.translate("ConfirmDialog", u"\u53d6\u6d88", None))
        self.confirmButton.setText(QCoreApplication.translate("ConfirmDialog", u"\u786e\u8ba4\u79fb\u52a8", None))
    # retranslateUi

