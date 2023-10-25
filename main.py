from loguru import logger
import sys

from PySide6.QtWidgets import QApplication

from connections import Database
from views import MainWindow


# from family import FamilyWindow
from person import PersonWindow

class Staff ():
    def __init__(self):
        self.db = Database()
        self.db.create_connection()
        self.mwindow = MainWindow()
    

if __name__ == '__main__':
    app = QApplication(sys.argv)
    main_app = Staff()
    main_app.mwindow.show()
    sys.exit(app.exec())
