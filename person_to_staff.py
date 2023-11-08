from loguru import logger

from PySide6.QtWidgets import QDialog

from models import PersonModel

from ui_files.ui_person_to_staff_window import Ui_appoint_Dialog

class PersonToStaffWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_person_to_staff = Ui_appoint_Dialog()
        self.ui_person_to_staff.setupUi(self)
        self.set_person_to_staff_table()
        self.set_buttons_bindings()


    def set_person_to_staff_table(self):
        self.appoint_person_model = PersonModel()
        self.ui_person_to_staff.tv_person_appoint.setModel(self.appoint_person_model)


    def set_buttons_bindings(self):
        self.ui_person_to_staff.btn_appoint.clicked.connect(self.appoint_person)
        self.ui_person_to_staff.btn_cancel.clicked.connect(self.close)
        self.ui_person_to_staff.le_search.textChanged.connect(self.change_person_filter)


    def appoint_person(self):
        pass

    def change_person_filter(self, filter_str):
        self.appoint_person_model.setFilter(f"person.last_name LIKE '%{filter_str.upper()}%'")
