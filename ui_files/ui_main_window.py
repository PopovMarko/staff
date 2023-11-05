# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_windowiJADwW.ui'
##
## Created by: Qt User Interface Compiler version 6.6.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QMenu, QMenuBar,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTableView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1131, 707)
        self.action = QAction(MainWindow)
        self.action.setObjectName(u"action")
        self.action_orders = QAction(MainWindow)
        self.action_orders.setObjectName(u"action_orders")
        self.action_staff = QAction(MainWindow)
        self.action_staff.setObjectName(u"action_staff")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.le_lastname_search = QLineEdit(self.centralwidget)
        self.le_lastname_search.setObjectName(u"le_lastname_search")
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.le_lastname_search.sizePolicy().hasHeightForWidth())
        self.le_lastname_search.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.le_lastname_search)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.btn_person_view = QPushButton(self.centralwidget)
        self.btn_person_view.setObjectName(u"btn_person_view")

        self.verticalLayout.addWidget(self.btn_person_view)


        self.horizontalLayout.addLayout(self.verticalLayout)

        self.tw_person = QTableView(self.centralwidget)
        self.tw_person.setObjectName(u"tw_person")

        self.horizontalLayout.addWidget(self.tw_person)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1131, 22))
        self.menu = QMenu(self.menubar)
        self.menu.setObjectName(u"menu")
        self.menu_2 = QMenu(self.menubar)
        self.menu_2.setObjectName(u"menu_2")
        self.menu_3 = QMenu(self.menubar)
        self.menu_3.setObjectName(u"menu_3")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu.menuAction())
        self.menubar.addAction(self.menu_2.menuAction())
        self.menubar.addAction(self.menu_3.menuAction())
        self.menu.addAction(self.action)
        self.menu_3.addAction(self.action_orders)
        self.menu_3.addAction(self.action_staff)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.action.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0456\u0434\u043a\u0440\u0438\u0442\u0438", None))
        self.action_orders.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u043a\u0430\u0437\u0438", None))
        self.action_staff.setText(QCoreApplication.translate("MainWindow", u"\u0428\u0442\u0430\u0442\u043d\u0438\u0439 \u0440\u043e\u0437\u043a\u043b\u0430\u0434", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0448\u0443\u043a \u0437\u0430 \u043f\u0440\u0438\u0437\u0432\u0438\u0449\u0435\u043c", None))
        self.btn_person_view.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0435\u0440\u0435\u0433\u043b\u044f\u043d\u0443\u0442\u0438", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0439\u043b", None))
        self.menu_2.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0430\u0432\u043a\u0430", None))
        self.menu_3.setTitle(QCoreApplication.translate("MainWindow", u"\u0411\u0430\u0437\u0430 \u0434\u0430\u043d\u0438\u0445", None))
    # retranslateUi

