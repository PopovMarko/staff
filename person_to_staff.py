from loguru import logger

from PySide6.QtWidgets import QAbstractItemView, QDialog

from models import PersonModel

from ui_files.ui_person_to_staff_window import Ui_appoint_Dialog

class PersonToStaffWindow(QDialog):
    def __init__(self, staff_window, staff_id):
        super().__init__()
        self.ui_person_to_staff = Ui_appoint_Dialog()
        self.ui_person_to_staff.setupUi(self)
        self.set_person_to_staff_table()
        self.set_buttons_bindings()
        self.staff_window = staff_window
        self.staff_id = staff_id


    def set_person_to_staff_table(self):
        self.appoint_person_model = PersonModel()
        self.ui_person_to_staff.tv_person_appoint.setModel(self.appoint_person_model)
        self.ui_person_to_staff.tv_person_appoint.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui_person_to_staff.tv_person_appoint.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.ui_person_to_staff.tv_person_appoint.setColumnHidden(1, True)
        self.ui_person_to_staff.tv_person_appoint.setColumnHidden(6, True)
        self.ui_person_to_staff.tv_person_appoint.setColumnHidden(7, True)


    def set_buttons_bindings(self):
        self.ui_person_to_staff.btn_appoint.clicked.connect(self.appoint_person)
        self.ui_person_to_staff.btn_cancel.clicked.connect(self.close)
        self.ui_person_to_staff.le_search.textChanged.connect(self.change_person_filter)


    def appoint_person(self):
        if self.ui_person_to_staff.tv_person_appoint.selectionModel().hasSelection():
            self.staff_window.person_id_to_staff = self.ui_person_to_staff.tv_person_appoint.selectionModel().selectedRows()[0].data()
            staff_index = self.staff_window.staff_model.match(self.staff_window.staff_model.index(0,0), 0, self.staff_id, -1 )[0]
            staff_index_tochange = self.staff_window.staff_model.index(staff_index.row(), 7)
            
            self.staff_window.staff_model.setData(staff_index_tochange, self.staff_window.person_id_to_staff)

            self.close()
            

    def change_person_filter(self, filter_str):
        self.appoint_person_model.setFilter(f"person.last_name LIKE '%{filter_str.upper()}%'")
