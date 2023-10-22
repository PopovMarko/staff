from loguru import logger

from PySide6.QtWidgets import QDialog

# from PySide6.QSql import QSqlRelationalModel
from ui_files.ui_person_window import Ui_person_Dialog

class PersonWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_person = Ui_person_Dialog()
        self.ui_person.setupUi(self)

