# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'person_to_staff_position_windowzCNKDR.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QHeaderView,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTableView, QVBoxLayout, QWidget)

class Ui_appoint_Dialog(object):
    def setupUi(self, appoint_Dialog):
        if not appoint_Dialog.objectName():
            appoint_Dialog.setObjectName(u"appoint_Dialog")
        appoint_Dialog.setWindowModality(Qt.NonModal)
        appoint_Dialog.resize(869, 289)
        appoint_Dialog.setModal(True)
        self.verticalLayout = QVBoxLayout(appoint_Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.tv_person_appoint = QTableView(appoint_Dialog)
        self.tv_person_appoint.setObjectName(u"tv_person_appoint")

        self.verticalLayout.addWidget(self.tv_person_appoint)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.le_search = QLineEdit(appoint_Dialog)
        self.le_search.setObjectName(u"le_search")

        self.horizontalLayout.addWidget(self.le_search)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_cancel = QPushButton(appoint_Dialog)
        self.btn_cancel.setObjectName(u"btn_cancel")

        self.horizontalLayout.addWidget(self.btn_cancel)

        self.btn_appoint = QPushButton(appoint_Dialog)
        self.btn_appoint.setObjectName(u"btn_appoint")

        self.horizontalLayout.addWidget(self.btn_appoint)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(appoint_Dialog)

        QMetaObject.connectSlotsByName(appoint_Dialog)
    # setupUi

    def retranslateUi(self, appoint_Dialog):
        appoint_Dialog.setWindowTitle(QCoreApplication.translate("appoint_Dialog", u"\u0412\u0438\u0431\u0456\u0440 \u0432\u0456\u0439\u0441\u044c\u043a\u043e\u0432\u043e\u0441\u043b\u0443\u0436\u0431\u043e\u0432\u0446\u044f \u043d\u0430 \u043f\u043e\u0441\u0430\u0434\u0443", None))
        self.btn_cancel.setText(QCoreApplication.translate("appoint_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_appoint.setText(QCoreApplication.translate("appoint_Dialog", u"\u041f\u0440\u0438\u0437\u043d\u0430\u0447\u0438\u0442\u0438", None))
    # retranslateUi

