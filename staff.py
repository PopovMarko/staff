from loguru import logger

from PySide6.QtCore import QModelIndex
from PySide6.QtSql import QSqlTableModel
from PySide6.QtWidgets import QAbstractItemView, QDialog

from ui_files.ui_staff_window import Ui_staff_Dialog

from models import StaffModel

from person_to_staff import PersonToStaffWindow

class StaffWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_staff = Ui_staff_Dialog()
        self.ui_staff.setupUi(self)
        self.set_staff_table()
        self.set_button_bindings()

    def set_staff_table(self):
        self.staff_model = StaffModel()
        self.ui_staff.tv_staff.setModel(self.staff_model)
        self.ui_staff.tv_staff.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui_staff.tv_staff.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.ui_staff.tv_staff.setColumnHidden(1, True)
        self.ui_staff.tv_staff.setColumnHidden(6, True)
        self.ui_staff.tv_staff.setColumnHidden(7, True)

    def set_button_bindings(self):
        self.ui_staff.le_staff_search.textChanged.connect(self.change_staff_filter)
        self.ui_staff.btn_vacancy.toggled.connect(self.change_staff_filter)
        self.ui_staff.btn_free_position.clicked.connect(self.set_free_position)
        self.ui_staff.btn_appoint_position.clicked.connect(self.appoint_position)

    def change_staff_filter(self):
        filter_text = self.ui_staff.le_staff_search.text()
        if self.ui_staff.btn_vacancy.isChecked():
            self.staff_model.setFilter(f"staff.name LIKE '%{filter_text}%' and staff.person_id is null")
        else:
            self.staff_model.setFilter(f"staff.name LIKE '%{filter_text}%'")

    def set_free_position(self):
        if self.ui_staff.tv_staff.selectionModel().hasSelection():
            staff_id = self.ui_staff.tv_staff.selectionModel().selectedRows()[0].data()
            staff_index = self.staff_model.match(self.staff_model.index(0,0), 0, staff_id, -1 )[0]
            staff_index_tochange = self.staff_model.index(staff_index.row(), 7)
            self.staff_model.setData(staff_index_tochange, 'null')


    def appoint_position(self):
        if self.ui_staff.tv_staff.selectionModel().hasSelection():
            staff_id = self.ui_staff.tv_staff.selectionModel().selectedRows()[0].data()
            self.person_to_staff = PersonToStaffWindow(self, staff_id)
            self.person_to_staff.show()
            

    def add_order(self):
        pass

    def save_all(self):
        pass
