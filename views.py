from PySide6.QtWidgets import QMainWindow

from ui_files.ui_main_window import Ui_MainWindow



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.main_window = Ui_MainWindow()
        self.main_window.setupUi(self)
        self.set_menu_bindings()

    def set_menu_bindings(self):
        pass

