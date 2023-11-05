
from PySide6.QtSql import QSqlTableModel
from PySide6.QtWidgets import QDialog

from ui_files.ui_staff_window import Ui_staff_Dialog

from models import StaffModel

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

    def set_button_bindings(self):
        # self.ui_staff.btn_add.clicked.connect(self.add_order)
        # self.ui_staff.btn_save.clicked.connect(self.save_all)
        # self.ui_staff.btn_cancel.clicked.connect(self.close)
        self.ui_staff.le_staff_search.textChanged.connect(self.change_staff_filter)

    def change_staff_filter(self, filter_text):
        self.staff_model.setFilter(f"staff.name LIKE '%{filter_text}%'")

    def add_order(self):
        pass

    def save_all(self):
        pass
