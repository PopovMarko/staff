# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'person_windowDfGReC.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QFrame,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPlainTextEdit, QPushButton, QSizePolicy,
    QSpacerItem, QTabWidget, QTableView, QTextBrowser,
    QToolBox, QVBoxLayout, QWidget)

class Ui_person_Dialog(object):
    def setupUi(self, person_Dialog):
        if not person_Dialog.objectName():
            person_Dialog.setObjectName(u"person_Dialog")
        person_Dialog.resize(1060, 738)
        self.gridLayout_2 = QGridLayout(person_Dialog)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame_3 = QFrame(person_Dialog)
        self.frame_3.setObjectName(u"frame_3")
        sizePolicy = QSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(12)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame_3.sizePolicy().hasHeightForWidth())
        self.frame_3.setSizePolicy(sizePolicy)
        self.frame_3.setFrameShape(QFrame.Panel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.frame_3.setLineWidth(3)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.toolBox_2 = QToolBox(self.frame_3)
        self.toolBox_2.setObjectName(u"toolBox_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.toolBox_2.sizePolicy().hasHeightForWidth())
        self.toolBox_2.setSizePolicy(sizePolicy1)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.page_5.setGeometry(QRect(0, 0, 368, 546))
        self.formLayout_2 = QFormLayout(self.page_5)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.label_5 = QLabel(self.page_5)
        self.label_5.setObjectName(u"label_5")

        self.formLayout_2.setWidget(0, QFormLayout.LabelRole, self.label_5)

        self.tl_mil_serial = QLabel(self.page_5)
        self.tl_mil_serial.setObjectName(u"tl_mil_serial")

        self.formLayout_2.setWidget(0, QFormLayout.FieldRole, self.tl_mil_serial)

        self.label_6 = QLabel(self.page_5)
        self.label_6.setObjectName(u"label_6")

        self.formLayout_2.setWidget(1, QFormLayout.LabelRole, self.label_6)

        self.tl_mil_number = QLabel(self.page_5)
        self.tl_mil_number.setObjectName(u"tl_mil_number")

        self.formLayout_2.setWidget(1, QFormLayout.FieldRole, self.tl_mil_number)

        self.label_8 = QLabel(self.page_5)
        self.label_8.setObjectName(u"label_8")

        self.formLayout_2.setWidget(2, QFormLayout.LabelRole, self.label_8)

        self.label_10 = QLabel(self.page_5)
        self.label_10.setObjectName(u"label_10")

        self.formLayout_2.setWidget(3, QFormLayout.LabelRole, self.label_10)

        self.tl_issue_date = QLabel(self.page_5)
        self.tl_issue_date.setObjectName(u"tl_issue_date")

        self.formLayout_2.setWidget(3, QFormLayout.FieldRole, self.tl_issue_date)

        self.label_27 = QLabel(self.page_5)
        self.label_27.setObjectName(u"label_27")

        self.formLayout_2.setWidget(4, QFormLayout.LabelRole, self.label_27)

        self.tl_serv_type = QLabel(self.page_5)
        self.tl_serv_type.setObjectName(u"tl_serv_type")

        self.formLayout_2.setWidget(4, QFormLayout.FieldRole, self.tl_serv_type)

        self.label_29 = QLabel(self.page_5)
        self.label_29.setObjectName(u"label_29")

        self.formLayout_2.setWidget(5, QFormLayout.LabelRole, self.label_29)

        self.label_11 = QLabel(self.page_5)
        self.label_11.setObjectName(u"label_11")

        self.formLayout_2.setWidget(6, QFormLayout.LabelRole, self.label_11)

        self.tl_engage_date = QLabel(self.page_5)
        self.tl_engage_date.setObjectName(u"tl_engage_date")

        self.formLayout_2.setWidget(6, QFormLayout.FieldRole, self.tl_engage_date)

        self.label_14 = QLabel(self.page_5)
        self.label_14.setObjectName(u"label_14")

        self.formLayout_2.setWidget(7, QFormLayout.LabelRole, self.label_14)

        self.tl_dissmiss_date = QLabel(self.page_5)
        self.tl_dissmiss_date.setObjectName(u"tl_dissmiss_date")

        self.formLayout_2.setWidget(7, QFormLayout.FieldRole, self.tl_dissmiss_date)

        self.tb_mil_issue_dep = QPlainTextEdit(self.page_5)
        self.tb_mil_issue_dep.setObjectName(u"tb_mil_issue_dep")
        sizePolicy1.setHeightForWidth(self.tb_mil_issue_dep.sizePolicy().hasHeightForWidth())
        self.tb_mil_issue_dep.setSizePolicy(sizePolicy1)

        self.formLayout_2.setWidget(2, QFormLayout.FieldRole, self.tb_mil_issue_dep)

        self.tb_engage_dep = QPlainTextEdit(self.page_5)
        self.tb_engage_dep.setObjectName(u"tb_engage_dep")
        sizePolicy1.setHeightForWidth(self.tb_engage_dep.sizePolicy().hasHeightForWidth())
        self.tb_engage_dep.setSizePolicy(sizePolicy1)

        self.formLayout_2.setWidget(5, QFormLayout.FieldRole, self.tb_engage_dep)

        self.toolBox_2.addItem(self.page_5, u"\u0412\u0456\u0439\u0441\u044c\u043a\u043e\u0432\u0438\u0439 \u043a\u0432\u0438\u0442\u043e\u043a")
        self.page_7 = QWidget()
        self.page_7.setObjectName(u"page_7")
        self.page_7.setGeometry(QRect(0, 0, 368, 546))
        self.verticalLayout_3 = QVBoxLayout(self.page_7)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.gridLayout_5 = QGridLayout()
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.label_13 = QLabel(self.page_7)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout_5.addWidget(self.label_13, 0, 0, 1, 1)

        self.label_passport_serial = QLabel(self.page_7)
        self.label_passport_serial.setObjectName(u"label_passport_serial")

        self.gridLayout_5.addWidget(self.label_passport_serial, 0, 1, 1, 1)

        self.label_16 = QLabel(self.page_7)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout_5.addWidget(self.label_16, 1, 0, 1, 1)

        self.label_passport_number = QLabel(self.page_7)
        self.label_passport_number.setObjectName(u"label_passport_number")

        self.gridLayout_5.addWidget(self.label_passport_number, 1, 1, 1, 1)

        self.label_18 = QLabel(self.page_7)
        self.label_18.setObjectName(u"label_18")

        self.gridLayout_5.addWidget(self.label_18, 2, 0, 1, 1)

        self.label_19 = QLabel(self.page_7)
        self.label_19.setObjectName(u"label_19")

        self.gridLayout_5.addWidget(self.label_19, 3, 0, 1, 1)

        self.label_passport_issdate = QLabel(self.page_7)
        self.label_passport_issdate.setObjectName(u"label_passport_issdate")

        self.gridLayout_5.addWidget(self.label_passport_issdate, 3, 1, 1, 1)

        self.tb_passport_issdep = QTextBrowser(self.page_7)
        self.tb_passport_issdep.setObjectName(u"tb_passport_issdep")
        sizePolicy2 = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.tb_passport_issdep.sizePolicy().hasHeightForWidth())
        self.tb_passport_issdep.setSizePolicy(sizePolicy2)

        self.gridLayout_5.addWidget(self.tb_passport_issdep, 2, 1, 1, 1)


        self.verticalLayout_3.addLayout(self.gridLayout_5)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_3)

        self.toolBox_2.addItem(self.page_7, u"\u041f\u0430\u0441\u043f\u043e\u0440\u0442")
        self.page_8 = QWidget()
        self.page_8.setObjectName(u"page_8")
        self.page_8.setGeometry(QRect(0, 0, 256, 546))
        self.toolBox_2.addItem(self.page_8, u"\u041f\u043e\u0441\u0432\u0456\u0434\u0447\u0435\u043d\u043d\u044f \u0423\u0411\u0414")
        self.page_6 = QWidget()
        self.page_6.setObjectName(u"page_6")
        self.page_6.setGeometry(QRect(0, 0, 256, 546))
        self.toolBox_2.addItem(self.page_6, u"\u0406\u041f\u041d")

        self.horizontalLayout_2.addWidget(self.toolBox_2)


        self.gridLayout.addWidget(self.frame_3, 0, 2, 2, 1)

        self.frame_4 = QFrame(person_Dialog)
        self.frame_4.setObjectName(u"frame_4")
        sizePolicy3 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy3.setHorizontalStretch(15)
        sizePolicy3.setVerticalStretch(10)
        sizePolicy3.setHeightForWidth(self.frame_4.sizePolicy().hasHeightForWidth())
        self.frame_4.setSizePolicy(sizePolicy3)
        self.frame_4.setFrameShape(QFrame.Panel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.frame_4.setLineWidth(3)
        self.verticalLayout_4 = QVBoxLayout(self.frame_4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.tabWidget = QTabWidget(self.frame_4)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setElideMode(Qt.ElideRight)
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_9 = QVBoxLayout(self.tab)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.tv_orders = QTableView(self.tab)
        self.tv_orders.setObjectName(u"tv_orders")

        self.verticalLayout_9.addWidget(self.tv_orders)

        self.tabWidget.addTab(self.tab, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.verticalLayout_7 = QVBoxLayout(self.tab_4)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.tv_missions = QTableView(self.tab_4)
        self.tv_missions.setObjectName(u"tv_missions")

        self.verticalLayout_7.addWidget(self.tv_missions)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.btn_mission_add = QPushButton(self.tab_4)
        self.btn_mission_add.setObjectName(u"btn_mission_add")

        self.horizontalLayout_11.addWidget(self.btn_mission_add)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_3)

        self.btn_mission_delete = QPushButton(self.tab_4)
        self.btn_mission_delete.setObjectName(u"btn_mission_delete")

        self.horizontalLayout_11.addWidget(self.btn_mission_delete)

        self.btn_mission_cancel = QPushButton(self.tab_4)
        self.btn_mission_cancel.setObjectName(u"btn_mission_cancel")

        self.horizontalLayout_11.addWidget(self.btn_mission_cancel)

        self.btn_mission_save = QPushButton(self.tab_4)
        self.btn_mission_save.setObjectName(u"btn_mission_save")

        self.horizontalLayout_11.addWidget(self.btn_mission_save)


        self.verticalLayout_7.addLayout(self.horizontalLayout_11)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.verticalLayout_5 = QVBoxLayout(self.tab_2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.tv_vacation = QTableView(self.tab_2)
        self.tv_vacation.setObjectName(u"tv_vacation")

        self.verticalLayout_5.addWidget(self.tv_vacation)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.btn_vacation_add = QPushButton(self.tab_2)
        self.btn_vacation_add.setObjectName(u"btn_vacation_add")

        self.horizontalLayout_9.addWidget(self.btn_vacation_add)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer)

        self.btn_vacation_delete = QPushButton(self.tab_2)
        self.btn_vacation_delete.setObjectName(u"btn_vacation_delete")

        self.horizontalLayout_9.addWidget(self.btn_vacation_delete)

        self.btn_vacation_cancel = QPushButton(self.tab_2)
        self.btn_vacation_cancel.setObjectName(u"btn_vacation_cancel")

        self.horizontalLayout_9.addWidget(self.btn_vacation_cancel)

        self.btn_vacation_save = QPushButton(self.tab_2)
        self.btn_vacation_save.setObjectName(u"btn_vacation_save")

        self.horizontalLayout_9.addWidget(self.btn_vacation_save)


        self.verticalLayout_5.addLayout(self.horizontalLayout_9)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.verticalLayout_6 = QVBoxLayout(self.tab_3)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.tv_treatment = QTableView(self.tab_3)
        self.tv_treatment.setObjectName(u"tv_treatment")

        self.verticalLayout_6.addWidget(self.tv_treatment)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.btn_treatment_add = QPushButton(self.tab_3)
        self.btn_treatment_add.setObjectName(u"btn_treatment_add")

        self.horizontalLayout_10.addWidget(self.btn_treatment_add)

        self.btn_treatment_view = QPushButton(self.tab_3)
        self.btn_treatment_view.setObjectName(u"btn_treatment_view")

        self.horizontalLayout_10.addWidget(self.btn_treatment_view)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_2)

        self.btn_treatment_delete = QPushButton(self.tab_3)
        self.btn_treatment_delete.setObjectName(u"btn_treatment_delete")

        self.horizontalLayout_10.addWidget(self.btn_treatment_delete)

        self.btn_treatment_cancel = QPushButton(self.tab_3)
        self.btn_treatment_cancel.setObjectName(u"btn_treatment_cancel")

        self.horizontalLayout_10.addWidget(self.btn_treatment_cancel)

        self.btn_treatment_save = QPushButton(self.tab_3)
        self.btn_treatment_save.setObjectName(u"btn_treatment_save")

        self.horizontalLayout_10.addWidget(self.btn_treatment_save)


        self.verticalLayout_6.addLayout(self.horizontalLayout_10)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_7 = QWidget()
        self.tab_7.setObjectName(u"tab_7")
        self.verticalLayout_2 = QVBoxLayout(self.tab_7)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.te_education = QPlainTextEdit(self.tab_7)
        self.te_education.setObjectName(u"te_education")

        self.verticalLayout_2.addWidget(self.te_education)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_5)

        self.btn_cancel_education = QPushButton(self.tab_7)
        self.btn_cancel_education.setObjectName(u"btn_cancel_education")

        self.horizontalLayout_5.addWidget(self.btn_cancel_education)

        self.btn_save_education = QPushButton(self.tab_7)
        self.btn_save_education.setObjectName(u"btn_save_education")

        self.horizontalLayout_5.addWidget(self.btn_save_education)


        self.verticalLayout_2.addLayout(self.horizontalLayout_5)

        self.tabWidget.addTab(self.tab_7, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.horizontalLayout_4 = QHBoxLayout(self.tab_5)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        self.label_4 = QLabel(self.tab_5)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(0, QFormLayout.LabelRole, self.label_4)

        self.pt_wife = QPlainTextEdit(self.tab_5)
        self.pt_wife.setObjectName(u"pt_wife")
        sizePolicy4 = QSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.pt_wife.sizePolicy().hasHeightForWidth())
        self.pt_wife.setSizePolicy(sizePolicy4)

        self.formLayout.setWidget(0, QFormLayout.FieldRole, self.pt_wife)

        self.label_25 = QLabel(self.tab_5)
        self.label_25.setObjectName(u"label_25")

        self.formLayout.setWidget(1, QFormLayout.LabelRole, self.label_25)

        self.le_wife_tel = QLineEdit(self.tab_5)
        self.le_wife_tel.setObjectName(u"le_wife_tel")
        sizePolicy5 = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.le_wife_tel.sizePolicy().hasHeightForWidth())
        self.le_wife_tel.setSizePolicy(sizePolicy5)

        self.formLayout.setWidget(1, QFormLayout.FieldRole, self.le_wife_tel)

        self.label_21 = QLabel(self.tab_5)
        self.label_21.setObjectName(u"label_21")

        self.formLayout.setWidget(2, QFormLayout.LabelRole, self.label_21)

        self.pt_wife_address = QPlainTextEdit(self.tab_5)
        self.pt_wife_address.setObjectName(u"pt_wife_address")
        sizePolicy5.setHeightForWidth(self.pt_wife_address.sizePolicy().hasHeightForWidth())
        self.pt_wife_address.setSizePolicy(sizePolicy5)
        self.pt_wife_address.setMaximumSize(QSize(16777215, 40))

        self.formLayout.setWidget(2, QFormLayout.FieldRole, self.pt_wife_address)

        self.label_22 = QLabel(self.tab_5)
        self.label_22.setObjectName(u"label_22")

        self.formLayout.setWidget(3, QFormLayout.LabelRole, self.label_22)

        self.pt_parents = QPlainTextEdit(self.tab_5)
        self.pt_parents.setObjectName(u"pt_parents")
        sizePolicy5.setHeightForWidth(self.pt_parents.sizePolicy().hasHeightForWidth())
        self.pt_parents.setSizePolicy(sizePolicy5)
        self.pt_parents.setMaximumSize(QSize(16777215, 40))

        self.formLayout.setWidget(3, QFormLayout.FieldRole, self.pt_parents)

        self.label_23 = QLabel(self.tab_5)
        self.label_23.setObjectName(u"label_23")

        self.formLayout.setWidget(4, QFormLayout.LabelRole, self.label_23)

        self.pt_parent_address = QPlainTextEdit(self.tab_5)
        self.pt_parent_address.setObjectName(u"pt_parent_address")
        sizePolicy5.setHeightForWidth(self.pt_parent_address.sizePolicy().hasHeightForWidth())
        self.pt_parent_address.setSizePolicy(sizePolicy5)
        self.pt_parent_address.setMaximumSize(QSize(16777215, 40))

        self.formLayout.setWidget(4, QFormLayout.FieldRole, self.pt_parent_address)

        self.label_24 = QLabel(self.tab_5)
        self.label_24.setObjectName(u"label_24")

        self.formLayout.setWidget(5, QFormLayout.LabelRole, self.label_24)

        self.pt_children = QPlainTextEdit(self.tab_5)
        self.pt_children.setObjectName(u"pt_children")
        sizePolicy5.setHeightForWidth(self.pt_children.sizePolicy().hasHeightForWidth())
        self.pt_children.setSizePolicy(sizePolicy5)
        self.pt_children.setMaximumSize(QSize(16777215, 40))

        self.formLayout.setWidget(5, QFormLayout.FieldRole, self.pt_children)


        self.verticalLayout_8.addLayout(self.formLayout)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.btn_family_cancel = QPushButton(self.tab_5)
        self.btn_family_cancel.setObjectName(u"btn_family_cancel")

        self.horizontalLayout_3.addWidget(self.btn_family_cancel)

        self.btn_family_save = QPushButton(self.tab_5)
        self.btn_family_save.setObjectName(u"btn_family_save")

        self.horizontalLayout_3.addWidget(self.btn_family_save)


        self.verticalLayout_8.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_4.addLayout(self.verticalLayout_8)

        self.tabWidget.addTab(self.tab_5, "")
        self.tab_6 = QWidget()
        self.tab_6.setObjectName(u"tab_6")
        self.tabWidget.addTab(self.tab_6, "")

        self.verticalLayout_4.addWidget(self.tabWidget)


        self.gridLayout.addWidget(self.frame_4, 1, 0, 1, 2)

        self.frame = QFrame(person_Dialog)
        self.frame.setObjectName(u"frame")
        sizePolicy6 = QSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.MinimumExpanding)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(15)
        sizePolicy6.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy6)
        self.frame.setMinimumSize(QSize(0, 0))
        self.frame.setFrameShape(QFrame.Panel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.frame.setLineWidth(3)
        self.horizontalLayout_7 = QHBoxLayout(self.frame)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_person_photo = QLabel(self.frame)
        self.label_person_photo.setObjectName(u"label_person_photo")
        self.label_person_photo.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_7.addWidget(self.label_person_photo)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        self.frame_2 = QFrame(person_Dialog)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMinimumSize(QSize(0, 0))
        self.frame_2.setStyleSheet(u"font times new roman 18")
        self.frame_2.setFrameShape(QFrame.Panel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.frame_2.setLineWidth(3)
        self.verticalLayout = QVBoxLayout(self.frame_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_staff_name = QLabel(self.frame_2)
        self.label_staff_name.setObjectName(u"label_staff_name")
        self.label_staff_name.setWordWrap(True)

        self.verticalLayout.addWidget(self.label_staff_name)

        self.label_person_rank = QLabel(self.frame_2)
        self.label_person_rank.setObjectName(u"label_person_rank")

        self.verticalLayout.addWidget(self.label_person_rank)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_person_last_name = QLabel(self.frame_2)
        self.label_person_last_name.setObjectName(u"label_person_last_name")
        sizePolicy7 = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Preferred)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.label_person_last_name.sizePolicy().hasHeightForWidth())
        self.label_person_last_name.setSizePolicy(sizePolicy7)
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(18)
        font.setBold(True)
        font.setItalic(False)
        self.label_person_last_name.setFont(font)

        self.horizontalLayout.addWidget(self.label_person_last_name)

        self.label_person_name = QLabel(self.frame_2)
        self.label_person_name.setObjectName(u"label_person_name")
        sizePolicy7.setHeightForWidth(self.label_person_name.sizePolicy().hasHeightForWidth())
        self.label_person_name.setSizePolicy(sizePolicy7)
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(18)
        font1.setBold(True)
        self.label_person_name.setFont(font1)

        self.horizontalLayout.addWidget(self.label_person_name)

        self.label_person_surname = QLabel(self.frame_2)
        self.label_person_surname.setObjectName(u"label_person_surname")
        sizePolicy7.setHeightForWidth(self.label_person_surname.sizePolicy().hasHeightForWidth())
        self.label_person_surname.setSizePolicy(sizePolicy7)
        self.label_person_surname.setFont(font1)

        self.horizontalLayout.addWidget(self.label_person_surname)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_person_sex = QLabel(self.frame_2)
        self.label_person_sex.setObjectName(u"label_person_sex")

        self.gridLayout_3.addWidget(self.label_person_sex, 4, 1, 1, 1)

        self.label_person_birth_date = QLabel(self.frame_2)
        self.label_person_birth_date.setObjectName(u"label_person_birth_date")

        self.gridLayout_3.addWidget(self.label_person_birth_date, 1, 1, 1, 1)

        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setLayoutDirection(Qt.LeftToRight)

        self.gridLayout_3.addWidget(self.label, 0, 0, 1, 1)

        self.label_7 = QLabel(self.frame_2)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout_3.addWidget(self.label_7, 1, 0, 1, 1)

        self.label_person_callsign = QLabel(self.frame_2)
        self.label_person_callsign.setObjectName(u"label_person_callsign")

        self.gridLayout_3.addWidget(self.label_person_callsign, 0, 1, 1, 1)

        self.label_2 = QLabel(self.frame_2)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_3.addWidget(self.label_2, 2, 0, 1, 1)

        self.label_9 = QLabel(self.frame_2)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_3.addWidget(self.label_9, 3, 0, 1, 1)

        self.label_3 = QLabel(self.frame_2)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout_3.addWidget(self.label_3, 4, 0, 1, 1)

        self.label_person_bloodtype = QLabel(self.frame_2)
        self.label_person_bloodtype.setObjectName(u"label_person_bloodtype")

        self.gridLayout_3.addWidget(self.label_person_bloodtype, 3, 1, 1, 1)

        self.label_person_tel = QLabel(self.frame_2)
        self.label_person_tel.setObjectName(u"label_person_tel")

        self.gridLayout_3.addWidget(self.label_person_tel, 2, 1, 1, 1)

        self.label_12 = QLabel(self.frame_2)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout_3.addWidget(self.label_12, 5, 0, 1, 1)

        self.label_person_tax_no = QLabel(self.frame_2)
        self.label_person_tax_no.setObjectName(u"label_person_tax_no")

        self.gridLayout_3.addWidget(self.label_person_tax_no, 5, 1, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout_3)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.gridLayout.addWidget(self.frame_2, 0, 1, 1, 1)


        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)


        self.retranslateUi(person_Dialog)

        self.toolBox_2.setCurrentIndex(3)
        self.tabWidget.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(person_Dialog)
    # setupUi

    def retranslateUi(self, person_Dialog):
        person_Dialog.setWindowTitle(QCoreApplication.translate("person_Dialog", u"Dialog", None))
        self.label_5.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u0435\u0440\u0456\u044f ", None))
        self.tl_mil_serial.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_6.setText(QCoreApplication.translate("person_Dialog", u"\u041d\u043e\u043c\u0435\u0440", None))
        self.tl_mil_number.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_8.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0438\u0434\u0430\u043d\u0438\u0439", None))
        self.label_10.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0430\u0442\u0430 \u0432\u0438\u0434\u0430\u0447\u0438", None))
        self.tl_issue_date.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_27.setText(QCoreApplication.translate("person_Dialog", u"\u0422\u0438\u043f \u043f\u0440\u0438\u0437\u043e\u0432\u0443", None))
        self.tl_serv_type.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_29.setText(QCoreApplication.translate("person_Dialog", u"\u041a\u0438\u043c \u043f\u0440\u0438\u0437\u0432\u0430\u043d\u0438\u0439", None))
        self.label_11.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0430\u0442\u0430 \u043f\u0440\u0438\u0437\u043e\u0432\u0443", None))
        self.tl_engage_date.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_14.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0430\u0442\u0430 \u0437\u0432\u0456\u043b\u044c\u043d\u0435\u043d\u043d\u044f", None))
        self.tl_dissmiss_date.setText(QCoreApplication.translate("person_Dialog", u"\u041f\u0440\u043e\u0445\u043e\u0434\u0438\u0442\u044c \u0441\u043b\u0443\u0436\u0431\u0443", None))
        self.toolBox_2.setItemText(self.toolBox_2.indexOf(self.page_5), QCoreApplication.translate("person_Dialog", u"\u0412\u0456\u0439\u0441\u044c\u043a\u043e\u0432\u0438\u0439 \u043a\u0432\u0438\u0442\u043e\u043a", None))
        self.label_13.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u0435\u0440\u0456\u044f ", None))
        self.label_passport_serial.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_16.setText(QCoreApplication.translate("person_Dialog", u"\u041d\u043e\u043c\u0435\u0440", None))
        self.label_passport_number.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.label_18.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0438\u0434\u0430\u043d\u0438\u0439", None))
        self.label_19.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0430\u0442\u0430 \u0432\u0438\u0434\u0430\u0447\u0438", None))
        self.label_passport_issdate.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
        self.toolBox_2.setItemText(self.toolBox_2.indexOf(self.page_7), QCoreApplication.translate("person_Dialog", u"\u041f\u0430\u0441\u043f\u043e\u0440\u0442", None))
        self.toolBox_2.setItemText(self.toolBox_2.indexOf(self.page_8), QCoreApplication.translate("person_Dialog", u"\u041f\u043e\u0441\u0432\u0456\u0434\u0447\u0435\u043d\u043d\u044f \u0423\u0411\u0414", None))
        self.toolBox_2.setItemText(self.toolBox_2.indexOf(self.page_6), QCoreApplication.translate("person_Dialog", u"\u0406\u041f\u041d", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("person_Dialog", u"\u041d\u0430\u043a\u0430\u0437\u0438", None))
        self.btn_mission_add.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.btn_mission_delete.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
        self.btn_mission_cancel.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_mission_save.setText(QCoreApplication.translate("person_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("person_Dialog", u"\u0412\u0456\u0434\u0440\u044f\u0434\u0436\u0435\u043d\u043d\u044f", None))
        self.btn_vacation_add.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.btn_vacation_delete.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
        self.btn_vacation_cancel.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_vacation_save.setText(QCoreApplication.translate("person_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("person_Dialog", u"\u0412\u0456\u0434\u043f\u0443\u0441\u0442\u043a\u0438", None))
        self.btn_treatment_add.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.btn_treatment_view.setText(QCoreApplication.translate("person_Dialog", u"\u041f\u0435\u0440\u0435\u0433\u043b\u044f\u043d\u0443\u0442\u0438", None))
        self.btn_treatment_delete.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
        self.btn_treatment_cancel.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_treatment_save.setText(QCoreApplication.translate("person_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("person_Dialog", u"\u041b\u0456\u043a\u0443\u0432\u0430\u043d\u043d\u044f", None))
        self.btn_cancel_education.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_save_education.setText(QCoreApplication.translate("person_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_7), QCoreApplication.translate("person_Dialog", u"\u041e\u0441\u0432\u0456\u0442\u0430", None))
        self.label_4.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0440\u0443\u0436\u0438\u043d\u0430 / \u0427\u043e\u043b\u043e\u0432\u0456\u043a", None))
        self.label_25.setText(QCoreApplication.translate("person_Dialog", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.label_21.setText(QCoreApplication.translate("person_Dialog", u"\u0410\u0434\u0440\u0435\u0441\u0430", None))
        self.label_22.setText(QCoreApplication.translate("person_Dialog", u"\u0411\u0430\u0442\u044c\u043a\u0438", None))
        self.label_23.setText(QCoreApplication.translate("person_Dialog", u"\u0410\u0434\u0440\u0435\u0441\u0430", None))
        self.label_24.setText(QCoreApplication.translate("person_Dialog", u"\u0414\u0456\u0442\u0438", None))
        self.btn_family_cancel.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
        self.btn_family_save.setText(QCoreApplication.translate("person_Dialog", u"\u0417\u0431\u0435\u0440\u0456\u0433\u0442\u0438", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), QCoreApplication.translate("person_Dialog", u"\u0420\u043e\u0434\u0438\u043d\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_6), QCoreApplication.translate("person_Dialog", u"\u041d\u0430\u0433\u043e\u0440\u043e\u0434\u0438", None))
        self.label_person_photo.setText(QCoreApplication.translate("person_Dialog", u"\u0424\u041e\u0422\u041e", None))
        self.label_staff_name.setText(QCoreApplication.translate("person_Dialog", u"\u043a\u043e\u043c\u0430\u043d\u0434\u0438\u0440 \u0440\u043e\u0442\u0438", None))
        self.label_person_rank.setText(QCoreApplication.translate("person_Dialog", u"\u043a\u0430\u043f\u0456\u0442\u0430\u043d", None))
        self.label_person_last_name.setText(QCoreApplication.translate("person_Dialog", u"\u0422\u0440\u043e\u0444\u0438\u043c\u0447\u0443\u043a", None))
        self.label_person_name.setText(QCoreApplication.translate("person_Dialog", u"\u041e\u043b\u0435\u0433", None))
        self.label_person_surname.setText(QCoreApplication.translate("person_Dialog", u"\u0412\u0456\u043a\u0442\u043e\u0440\u043e\u0432\u0438\u0447", None))
        self.label_person_sex.setText(QCoreApplication.translate("person_Dialog", u"\u0447", None))
        self.label_person_birth_date.setText(QCoreApplication.translate("person_Dialog", u"22.10.1999", None))
        self.label.setText(QCoreApplication.translate("person_Dialog", u"\u041f\u043e\u0437\u0438\u0432\u043d\u0438\u0439", None))
        self.label_7.setText(QCoreApplication.translate("person_Dialog", u"\u0434\u0430\u0442\u0430 \u043d\u0430\u0440\u043e\u0434\u0436\u0435\u043d\u043d\u044f", None))
        self.label_person_callsign.setText(QCoreApplication.translate("person_Dialog", u"\u0428\u0442\u0443\u0440\u043c\u0430\u043d", None))
        self.label_2.setText(QCoreApplication.translate("person_Dialog", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.label_9.setText(QCoreApplication.translate("person_Dialog", u"\u0413\u0440\u0443\u043f\u0430 \u043a\u0440\u043e\u0432\u0456", None))
        self.label_3.setText(QCoreApplication.translate("person_Dialog", u"\u0421\u0442\u0430\u0442\u044c", None))
        self.label_person_bloodtype.setText(QCoreApplication.translate("person_Dialog", u"2+", None))
        self.label_person_tel.setText(QCoreApplication.translate("person_Dialog", u"0673451287", None))
        self.label_12.setText(QCoreApplication.translate("person_Dialog", u"\u0406\u041f\u041d", None))
        self.label_person_tax_no.setText(QCoreApplication.translate("person_Dialog", u"TextLabel", None))
    # retranslateUi

