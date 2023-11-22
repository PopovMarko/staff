from PySide6.QtSql import QSqlRelationalDelegate
from loguru import logger

from PySide6.QtCore import QByteArray 

from PySide6.QtWidgets import QDialog, QDataWidgetMapper

# from PySide6.QSql import QSqlRelationalModel
from ui_files.ui_person_window import Ui_person_Dialog
from models import MissionsModel, OrdersModel, OrdersPersonModel, PersonModel, StaffModel, TreatmentModel, VacationsModel


class PersonWindow(QDialog):
    def __init__(self, person_id):
        super().__init__()
        self.person_id = person_id
        self.ui_person = Ui_person_Dialog()
        self.ui_person.setupUi(self)
        self.set_person_mapper()
        self.set_missions_table()
        self.set_treatments_table()
        self.set_vacation_table()
        self.set_family_table()
        self.set_orders_table()
        self.set_military_id_mapper()
        self.set_passport_mapper()

    def set_person_mapper(self):
        """Mapper for main frame of person window"""
        self.mapper = QDataWidgetMapper()
        self.person_model = PersonModel()
        self.person_model.setFilter(f'person.id = {self.person_id}')
        self.person_model.select()
        self.mapper.setModel(self.person_model)
        self.mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
        self.mapper.addMapping(self.ui_person.label_person_name, 1, b"text")
        self.mapper.addMapping(self.ui_person.label_person_surname, 2, b"text")
        self.mapper.addMapping(self.ui_person.label_person_last_name, 3, b"text")
        self.mapper.addMapping(self.ui_person.label_person_rank, 4, b"text")
        self.mapper.addMapping(self.ui_person.label_person_callsign, 5, b"text")
        self.mapper.addMapping(self.ui_person.label_person_tax_no, 9, b"text")
        self.mapper.addMapping(self.ui_person.label_person_tel, 10, b"text")
        self.mapper.addMapping(self.ui_person.label_person_birth_date, 11, b"text")
        self.mapper.addMapping(self.ui_person.te_education, 13)
        self.mapper.addMapping(self.ui_person.label_person_sex, 15, b"text")
        self.mapper.addMapping(self.ui_person.label_person_bloodtype, 16, b"text")
        self.mapper.addMapping(self.ui_person.label_person_photo, 17, b"text")
        self.mapper.toLast() 

        """Buttons bindings for education section"""
        self.ui_person.btn_save_education.clicked.connect(self.save_education)
        self.ui_person.btn_cancel_education.clicked.connect(self.mapper.revert)

        """Getting staff_full_name for main frame"""
        self.staff_name_model = StaffModel()
        filter_string = f"staff.person_id = {self.person_id}"
        self.staff_name_model.setFilter(filter_string)
        staff_name = self.staff_name_model.index(0, 2).data()
        self.ui_person.label_staff_name.setText(staff_name)

    def save_education(self):
        self.mapper.submit()
        self.person_model.submitAll()

        """
        Family section
        """

    def set_family_table(self):                
        """Set mapper"""
        self.family_mapper = QDataWidgetMapper()
        self.family_mapper.setModel(self.person_model.family_related_model)
        self.family_mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
        person_fk_family = self.person_model.data(self.person_model.index(0, 14))
        if not person_fk_family:
            self.person_model.family_related_model.insertRow(self.person_model.family_related_model.rowCount())
            family_row_number = self.person_model.family_related_model.rowCount()
            family_id_index = self.person_model.family_related_model.index(family_row_number - 1, 0)
            family_wife_index = self.person_model.family_related_model.index(family_row_number - 1, 1)
            self.person_model.family_related_model.setData(family_wife_index, ' ')
            self.person_model.family_related_model.submitAll()
            family_id = self.person_model.family_related_model.data(family_id_index)
            self.person_model.select()
            self.person_model.setData(self.person_model.index(0, 14), family_id)
            self.person_model.submitAll()
        self.person_model.family_related_model.setFilter(
                f"family.id = '{self.person_model.data(self.person_model.index(0, 14))}'")
        self.family_mapper.addMapping(self.ui_person.pt_parents, 1)
        self.family_mapper.addMapping(self.ui_person.pt_parent_address,2)
        self.family_mapper.addMapping(self.ui_person.pt_wife, 3, b"plainText")
        self.family_mapper.addMapping(self.ui_person.pt_wife_address,5)
        self.family_mapper.addMapping(self.ui_person.le_wife_tel, 4)
        self.family_mapper.addMapping(self.ui_person.pt_children,6)
        self.family_mapper.toLast()

        """Buttons bindings"""

        self.ui_person.btn_family_save.clicked.connect(self.save_family)
        self.ui_person.btn_family_cancel.clicked.connect(self.family_mapper.revert)

    def save_family(self):
        self.family_mapper.submit()
        self.person_model.family_related_model.submitAll()

        """
        Missions section
        """

    def set_missions_table(self):
        """Settings for missions tab on tabview widget"""
        self.missions_model = MissionsModel()
        self.ui_person.tv_missions.setModel(self.missions_model)
        self.missions_model.setFilter(self.person_id)

        

        """
        Treatment section
        """

    def set_treatments_table(self):
        self.treatments_model = TreatmentModel()
        self.ui_person.tv_treatment.setModel(self.treatments_model)
        self.treatments_model.setFilter(f'treatments.person_id = {self.person_id}')
        self.ui_person.tv_treatment.setColumnHidden(0, True)
        self.ui_person.tv_treatment.setColumnHidden(1, True)
        self.ui_person.tv_treatment.setColumnHidden(6, True)

        """Buttons bindings"""
        self.ui_person.btn_treatment_add.clicked.connect(self.add_treatment)
        self.ui_person.btn_treatment_view.clicked.connect(self.view_epicrisis)
        self.ui_person.btn_treatment_save.clicked.connect(self.treatments_model.submitAll)
        self.ui_person.btn_treatment_cancel.clicked.connect(self.treatments_model.revertAll)
        self.ui_person.btn_treatment_delete.clicked.connect(self.delete_treatment)


    def add_treatment(self):
        record = self.treatments_model.record()
        record.setValue(1, self.person_id)
        self.treatments_model.insertRecord(self.treatments_model.rowCount(), record)

    def view_epicrisis(self):
        pass

    def delete_treatment(self):
        self.treatments_model.removeRow(self.ui_person.tv_treatment.currentIndex().row())
        self.treatments_model.submitAll()


        """
        Vacations tab section
        """

    def set_vacation_table(self):
        self.vacations_model = VacationsModel()
        self.ui_person.tv_vacation.setModel(self.vacations_model)
        self.ui_person.tv_vacation.setColumnHidden(0, True)
        self.ui_person.tv_vacation.setColumnHidden(1, True)
        self.vacations_model.setFilter(f'vacations.person_id = {self.person_id}')
        self.ui_person.tv_vacation.setItemDelegate(QSqlRelationalDelegate(self))

        """Buttons bindings"""
        self.ui_person.btn_vacation_add.clicked.connect(self.add_vacation)
        self.ui_person.btn_vacation_save.clicked.connect(self.vacations_model.submitAll)
        self.ui_person.btn_vacation_cancel.clicked.connect(self.vacations_model.revertAll)
        self.ui_person.btn_vacation_delete.clicked.connect(self.delete_vacation)

    def add_vacation(self):
        record = self.vacations_model.record()
        record.setValue(1, self.person_id)
        self.vacations_model.insertRecord(self.vacations_model.rowCount(), record)


    def delete_vacation(self):
        self.vacations_model.removeRow(self.ui_person.tv_vacation.currentIndex().row())
        self.vacations_model.submitAll()

        """
        Orders tab section
        """

    def set_orders_table(self):
        self.orders_person_model = OrdersPersonModel(self.person_id)
        self.ui_person.tv_orders.setModel(self.orders_person_model)
        self.ui_person.tv_orders.setColumnHidden(0, True)
        self.ui_person.tv_orders.setColumnHidden(5, True)
        self.ui_person.tv_orders.setColumnHidden(6, True)

        """
        Military ID section
        """

    def set_military_id_mapper(self):
        self.military_id_mapper = QDataWidgetMapper()
        self.military_id_mapper.setModel(self.person_model.military_id_related_model)
        person_fk_mil = self.person_model.index(0,6).data()
        self.person_model.military_id_related_model.setFilter(f"military_id.id = {person_fk_mil}")
        self.military_id_mapper.addMapping(self.ui_person.tl_mil_serial, 1, b"text")
        self.military_id_mapper.addMapping(self.ui_person.tl_mil_number, 2, b"text")
        self.military_id_mapper.addMapping(self.ui_person.tl_issue_date, 3, b"text")
        self.military_id_mapper.addMapping(self.ui_person.tb_mil_issue_dep, 4)
        self.military_id_mapper.addMapping(self.ui_person.tl_serv_type, 5, b"text")
        self.military_id_mapper.addMapping(self.ui_person.tb_engage_dep, 6)
        self.military_id_mapper.addMapping(self.ui_person.tl_engage_date, 7, b"text")
        self.military_id_mapper.addMapping(self.ui_person.tl_dissmiss_date, 8, b"text")
        self.military_id_mapper.toLast()

        """
        Passport section
        """

    def set_passport_mapper(self):
        self.passport_mapper = QDataWidgetMapper()
        self.passport_mapper.setModel(self.person_model.passport_related_model)
        person_fk_passport = self.person_model.index(0, 8).data()
        self.person_model.passport_related_model.setFilter(f"passport.id = {person_fk_passport}")
        self.passport_mapper.addMapping(self.ui_person.label_passport_serial, 1, b"text")
        self.passport_mapper.addMapping(self.ui_person.label_passport_number, 2, b"text")
        self.passport_mapper.addMapping(self.ui_person.label_passport_issdate, 3, b"text")
        self.passport_mapper.addMapping(self.ui_person.tb_passport_issdep, 4)
        self.passport_mapper.toLast()













        





        

