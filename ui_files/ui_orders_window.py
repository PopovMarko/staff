# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'orders_windowMSOatv.ui'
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

class Ui_orders_Dialog(object):
    def setupUi(self, orders_Dialog):
        if not orders_Dialog.objectName():
            orders_Dialog.setObjectName(u"orders_Dialog")
        orders_Dialog.resize(778, 498)
        self.horizontalLayout_3 = QHBoxLayout(orders_Dialog)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(orders_Dialog)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.le_search_order = QLineEdit(orders_Dialog)
        self.le_search_order.setObjectName(u"le_search_order")
        sizePolicy = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.le_search_order.sizePolicy().hasHeightForWidth())
        self.le_search_order.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.le_search_order)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.tv_orders = QTableView(orders_Dialog)
        self.tv_orders.setObjectName(u"tv_orders")

        self.horizontalLayout_2.addWidget(self.tv_orders)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btn_add = QPushButton(orders_Dialog)
        self.btn_add.setObjectName(u"btn_add")

        self.horizontalLayout.addWidget(self.btn_add)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_cancel = QPushButton(orders_Dialog)
        self.btn_cancel.setObjectName(u"btn_cancel")

        self.horizontalLayout.addWidget(self.btn_cancel)

        self.btn_save = QPushButton(orders_Dialog)
        self.btn_save.setObjectName(u"btn_save")

        self.horizontalLayout.addWidget(self.btn_save)


        self.verticalLayout_2.addLayout(self.horizontalLayout)


        self.horizontalLayout_3.addLayout(self.verticalLayout_2)


        self.retranslateUi(orders_Dialog)

        QMetaObject.connectSlotsByName(orders_Dialog)
    # setupUi

    def retranslateUi(self, orders_Dialog):
        orders_Dialog.setWindowTitle(QCoreApplication.translate("orders_Dialog", u"\u041d\u0430\u043a\u0430\u0437\u0438", None))
        self.label.setText(QCoreApplication.translate("orders_Dialog", u"\u041f\u043e\u0448\u0443\u043a \u0437\u0430 \u043d\u043e\u043c\u0435\u0440\u043e\u043c", None))
        self.btn_add.setText(QCoreApplication.translate("orders_Dialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.btn_cancel.setText(QCoreApplication.translate("orders_Dialog", u"\u0412\u0456\u0434\u043c\u0456\u043d\u0438\u0442\u0438", None))
        self.btn_save.setText(QCoreApplication.translate("orders_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
    # retranslateUi

