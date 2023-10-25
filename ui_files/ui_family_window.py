# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'family_windowlXgXGC.ui'
##
## Created by: Qt User Interface Compiler version 6.6.0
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPlainTextEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_familyDialog(object):
    def setupUi(self, familyDialog):
        if not familyDialog.objectName():
            familyDialog.setObjectName(u"familyDialog")
        familyDialog.resize(617, 745)
        self.verticalLayout_4 = QVBoxLayout(familyDialog)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.frame = QFrame(familyDialog)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.te_parent = QPlainTextEdit(self.frame)
        self.te_parent.setObjectName(u"te_parent")

        self.verticalLayout.addWidget(self.te_parent)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.te_parent_address = QPlainTextEdit(self.frame)
        self.te_parent_address.setObjectName(u"te_parent_address")

        self.verticalLayout.addWidget(self.te_parent_address)


        self.verticalLayout_4.addWidget(self.frame)

        self.frame_2 = QFrame(familyDialog)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_4 = QLabel(self.frame_2)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_2.addWidget(self.label_4)

        self.te_wife = QPlainTextEdit(self.frame_2)
        self.te_wife.setObjectName(u"te_wife")

        self.verticalLayout_2.addWidget(self.te_wife)

        self.label_5 = QLabel(self.frame_2)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout_2.addWidget(self.label_5)

        self.te_wife_address = QPlainTextEdit(self.frame_2)
        self.te_wife_address.setObjectName(u"te_wife_address")

        self.verticalLayout_2.addWidget(self.te_wife_address)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_6 = QLabel(self.frame_2)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_4.addWidget(self.label_6)

        self.le_wife_tel = QLineEdit(self.frame_2)
        self.le_wife_tel.setObjectName(u"le_wife_tel")

        self.horizontalLayout_4.addWidget(self.le_wife_tel)


        self.verticalLayout_2.addLayout(self.horizontalLayout_4)


        self.verticalLayout_4.addWidget(self.frame_2)

        self.frame_3 = QFrame(familyDialog)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_7 = QLabel(self.frame_3)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout_3.addWidget(self.label_7)

        self.te_children = QPlainTextEdit(self.frame_3)
        self.te_children.setObjectName(u"te_children")

        self.verticalLayout_3.addWidget(self.te_children)


        self.verticalLayout_4.addWidget(self.frame_3)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_cancel = QPushButton(familyDialog)
        self.btn_cancel.setObjectName(u"btn_cancel")

        self.horizontalLayout.addWidget(self.btn_cancel)

        self.btn_save = QPushButton(familyDialog)
        self.btn_save.setObjectName(u"btn_save")

        self.horizontalLayout.addWidget(self.btn_save)


        self.verticalLayout_4.addLayout(self.horizontalLayout)


        self.retranslateUi(familyDialog)

        QMetaObject.connectSlotsByName(familyDialog)
    # setupUi

    def retranslateUi(self, familyDialog):
        familyDialog.setWindowTitle(QCoreApplication.translate("familyDialog", u"\u0421\u0456\u043c\u02bc\u044f", None))
        self.label.setText(QCoreApplication.translate("familyDialog", u"\u0411\u0430\u0442\u044c\u043a\u0438", None))
        self.label_2.setText(QCoreApplication.translate("familyDialog", u"\u0410\u0434\u0440\u0435\u0441\u0430", None))
        self.label_4.setText(QCoreApplication.translate("familyDialog", u"\u0414\u0440\u0443\u0436\u0438\u043d\u0430 / \u0427\u043e\u043b\u043e\u0432\u0456\u043a", None))
        self.label_5.setText(QCoreApplication.translate("familyDialog", u"\u0410\u0434\u0440\u0435\u0441\u0430", None))
        self.label_6.setText(QCoreApplication.translate("familyDialog", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.label_7.setText(QCoreApplication.translate("familyDialog", u"\u0414\u0456\u0442\u0438", None))
        self.btn_cancel.setText(QCoreApplication.translate("familyDialog", u"\u0412\u0456\u0434\u043c\u0456\u043d\u0438\u0442\u0438", None))
        self.btn_save.setText(QCoreApplication.translate("familyDialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
    # retranslateUi

