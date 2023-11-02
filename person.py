from loguru import logger

from PySide6.QtCore import QByteArray 

from PySide6.QtWidgets import QDialog, QDataWidgetMapper

# from PySide6.QSql import QSqlRelationalModel
from ui_files.ui_person_window import Ui_person_Dialog
from models import MissionsModel, PersonModel, TreatmentModel, VacationsModel

class PersonWindow(QDialog):
    def __init__(self, person_id):
        super().__init__()
        self.person_id = person_id
        self.ui_person = Ui_person_Dialog()
        self.ui_person.setupUi(self)
        self.set_mapper()
        self.set_missions_table()
        self.set_treatments_table()
        self.set_vacation_table()

    def set_mapper(self):
        self.mapper = QDataWidgetMapper()
        self.person_model = PersonModel()
        self.person_model.setFilter(f'person_staff.id = {self.person_id}')
        self.person_model.select()
        self.mapper.setModel(self.person_model)
        self.mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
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
        self.mapper.addMapping(self.ui_person.label_staff_name, 24, b"text")
        self.mapper.toLast() 

        self.family_mapper = QDataWidgetMapper()
        self.family_mapper.setModel(self.person_model.family_related_model)
        self.family_mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
        self.person_model.family_related_model.setFilter(
                f"family.wife = '{self.person_model.data(self.person_model.index(0, 16))}'"
                )
        self.family_mapper.addMapping(self.ui_person.pt_parents, 1)
        self.family_mapper.addMapping(self.ui_person.pt_parent_address,2)
        self.family_mapper.addMapping(self.ui_person.pt_wife, 3, b"plainText")
        self.family_mapper.addMapping(self.ui_person.pt_wife_address,5)
        self.family_mapper.addMapping(self.ui_person.le_wife_tel, 4)
        self.family_mapper.addMapping(self.ui_person.pt_children,6)
        self.family_mapper.toLast()

    def set_missions_table(self):
        self.missions_model = MissionsModel()
        self.ui_person.tv_missions.setModel(self.missions_model)
        self.missions_model.setFilter(self.person_id)

    def set_treatments_table(self):
        self.treatments_model = TreatmentModel()
        self.ui_person.tv_treatment.setModel(self.treatments_model)
        self.treatments_model.setFilter(f'treatments.person_id = {self.person_id}')

    def set_vacation_table(self):
        self.vacations_model = VacationsModel()
        self.ui_person.tv_vacation.setModel(self.vacations_model)
        self.vacations_model.setFilter(f'vacations.person_id = {self.person_id}')


