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


    """debug section"""
    
    # family_window = FamilyWindow()
    # family_window.add_new_family()
    # family_window.show()
    person_window = PersonWindow()
    person_window.show()
    """end section"""

    sys.exit(app.exec())
