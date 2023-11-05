# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'staff_windowzDtLNf.ui'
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
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QTableView, QVBoxLayout, QWidget)

class Ui_staff_Dialog(object):
    def setupUi(self, staff_Dialog):
        if not staff_Dialog.objectName():
            staff_Dialog.setObjectName(u"staff_Dialog")
        staff_Dialog.resize(1108, 628)
        self.horizontalLayout = QHBoxLayout(staff_Dialog)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(staff_Dialog)
        self.label.setObjectName(u"label")
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.label)

        self.le_staff_search = QLineEdit(staff_Dialog)
        self.le_staff_search.setObjectName(u"le_staff_search")
        sizePolicy1 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.le_staff_search.sizePolicy().hasHeightForWidth())
        self.le_staff_search.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.le_staff_search)

        self.btn_vacancy = QPushButton(staff_Dialog)
        self.btn_vacancy.setObjectName(u"btn_vacancy")
        sizePolicy1.setHeightForWidth(self.btn_vacancy.sizePolicy().hasHeightForWidth())
        self.btn_vacancy.setSizePolicy(sizePolicy1)
        self.btn_vacancy.setCheckable(True)

        self.verticalLayout.addWidget(self.btn_vacancy)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.btn_free_position = QPushButton(staff_Dialog)
        self.btn_free_position.setObjectName(u"btn_free_position")
        sizePolicy1.setHeightForWidth(self.btn_free_position.sizePolicy().hasHeightForWidth())
        self.btn_free_position.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.btn_free_position)

        self.btn_appoint_position = QPushButton(staff_Dialog)
        self.btn_appoint_position.setObjectName(u"btn_appoint_position")
        sizePolicy1.setHeightForWidth(self.btn_appoint_position.sizePolicy().hasHeightForWidth())
        self.btn_appoint_position.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.btn_appoint_position)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.btn_add_position = QPushButton(staff_Dialog)
        self.btn_add_position.setObjectName(u"btn_add_position")
        sizePolicy1.setHeightForWidth(self.btn_add_position.sizePolicy().hasHeightForWidth())
        self.btn_add_position.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.btn_add_position)

        self.btn_delete_position = QPushButton(staff_Dialog)
        self.btn_delete_position.setObjectName(u"btn_delete_position")
        sizePolicy1.setHeightForWidth(self.btn_delete_position.sizePolicy().hasHeightForWidth())
        self.btn_delete_position.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.btn_delete_position)


        self.horizontalLayout.addLayout(self.verticalLayout)

        self.tv_staff = QTableView(staff_Dialog)
        self.tv_staff.setObjectName(u"tv_staff")

        self.horizontalLayout.addWidget(self.tv_staff)


        self.retranslateUi(staff_Dialog)

        QMetaObject.connectSlotsByName(staff_Dialog)
    # setupUi

    def retranslateUi(self, staff_Dialog):
        staff_Dialog.setWindowTitle(QCoreApplication.translate("staff_Dialog", u"\u0428\u0442\u0430\u0442\u043d\u0438\u0439 \u0440\u043e\u0437\u043a\u043b\u0430\u0434", None))
        self.label.setText(QCoreApplication.translate("staff_Dialog", u"\u041f\u043e\u0448\u0443\u043a \u0437\u0430 \u043d\u0430\u0437\u0432\u043e\u044e", None))
        self.btn_vacancy.setText(QCoreApplication.translate("staff_Dialog", u"\u0412\u0430\u043a\u0430\u043d\u0441\u0456\u0456", None))
        self.btn_free_position.setText(QCoreApplication.translate("staff_Dialog", u"\u0417\u0432\u0456\u043b\u044c\u043d\u0438\u0442\u0438 \u043f\u043e\u0441\u0430\u0434\u0443", None))
        self.btn_appoint_position.setText(QCoreApplication.translate("staff_Dialog", u"\u041f\u0440\u0438\u0437\u043d\u0430\u0447\u0438\u0442\u0438 \u043d\u0430 \u043f\u043e\u0441\u0430\u0434\u0443", None))
        self.btn_add_position.setText(QCoreApplication.translate("staff_Dialog", u"\u0414\u043e\u0434\u0430\u0442\u0438 \u0448\u0442\u0430\u0442\u043d\u0443 \u043f\u043e\u0441\u0430\u0434\u0443", None))
        self.btn_delete_position.setText(QCoreApplication.translate("staff_Dialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438 \u0448\u0442\u0430\u0442\u043d\u0443 \u043f\u043e\u0441\u0430\u0434\u0443", None))
    # retranslateUi

