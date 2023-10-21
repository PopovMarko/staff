
from PySide6.QtSql import QSqlTableModel


class FamilyModel(QSqlTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('family')

