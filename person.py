from loguru import logger

from PySide6.QtCore import QByteArray 

from PySide6.QtWidgets import QDialog, QDataWidgetMapper

# from PySide6.QSql import QSqlRelationalModel
from ui_files.ui_person_window import Ui_person_Dialog
from models import PersonModel

class PersonWindow(QDialog):
    def __init__(self, person_id):
        super().__init__()
        self.person_id = person_id
        self.ui_person = Ui_person_Dialog()
        self.ui_person.setupUi(self)
        self.set_mapper()

    def set_mapper(self):
        self.mapper = QDataWidgetMapper()
        self.person_model = PersonModel()
        self.person_model.setFilter(f'person.id = {self.person_id}')
        self.person_model.select()
        self.mapper.setModel(self.person_model)
        # self.mapper.addMapping(self.ui_person.label_staff_name, )
        self.mapper.addMapping(self.ui_person.label_person_rank, 4, b"text")
        self.mapper.addMapping(self.ui_person.label_person_last_name, 3, b"text")
        self.mapper.addMapping(self.ui_person.label_person_name, 1, b"text")
        self.mapper.addMapping(self.ui_person.label_person_surname, 2, b"text")
        self.mapper.addMapping(self.ui_person.label_person_callsign, 5, b"text")
        self.mapper.addMapping(self.ui_person.label_person_birth_date, 13, b"text")
        self.mapper.addMapping(self.ui_person.label_person_tel, 12, b"text")
        self.mapper.addMapping(self.ui_person.label_person_bloodtype, 20, b"text")
        self.mapper.addMapping(self.ui_person.label_person_sex, 17, b"text")
        self.mapper.addMapping(self.ui_person.label_person_photo, 21, b"text")
        self.mapper.toLast() 



