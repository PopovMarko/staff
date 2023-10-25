from loguru import logger

from PySide6.QtSql import QSqlRelationalTableModel, QSqlRelation, QSqlTableModel


class FamilyModel(QSqlTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('family')

class StaffModel(QSqlRelationalTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('staff')
        self.setRelation(7, QSqlRelation('person', 'id', 'last_name'))
        self.person_model = self.relationModel(7)
        logger.debug(self.person_model.tableName())

class PersonModel(QSqlRelationalTableModel):
    def __init__(self):
        super().__init__()
        self.setJoinMode(self.JoinMode.LeftJoin)
        self.setTable('person')
        self.setRelation(6, QSqlRelation('military_id', 'id', 'number'))
        self.setRelation(7, QSqlRelation('combatant_id', 'id', 'number'))
        self.setRelation(8, QSqlRelation('orders', 'id', 'number'))
        self.setRelation(9, QSqlRelation('orders', 'id', 'number'))
        self.setRelation(16, QSqlRelation('family', 'id', 'wife'))
        self.setRelation(17, QSqlRelation('orders', 'id', 'number'))
        self.setRelation(19, QSqlRelation('orders', 'id', 'number'))
        self.setRelation(10, QSqlRelation('passport', 'id', 'number'))
        # self.military_id_model = self.relationModel(6)
        self.select()
        
