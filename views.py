from loguru import logger
from PySide6.QtWidgets import QMainWindow, QAbstractItemView


from ui_files.ui_main_window import Ui_MainWindow
from models import PersonModel
from person import PersonWindow
from orders import OrdersWindow
from staff import StaffWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.main_window = Ui_MainWindow()
        self.main_window.setupUi(self)
        self.set_menu_bindings()
        self.set_button_bindings()
        self.person_model = PersonModel()
        self.main_window.tw_person.setModel(self.person_model)
        self.main_window.tw_person.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.main_window.tw_person.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)

    def set_menu_bindings(self):
        self.main_window.action_orders.triggered.connect(self.open_orders_window)
        self.main_window.action_staff.triggered.connect(self.open_staff_window)


    def open_orders_window(self):
        self.order_window = OrdersWindow()
        self.order_window.show()

    def set_button_bindings(self):
        self.main_window.btn_person_view.clicked.connect(self.open_person_window)
        self.main_window.le_lastname_search.textChanged.connect(self.change_person_filter)

    def open_person_window(self):
        person_id = self.person_model.data(
                self.person_model.index(self.main_window.tw_person.currentIndex().row(), 0))
        self.person_window = PersonWindow(person_id)
        self.person_window.show()

    def change_person_filter(self, filter_str):
        self.person_model.setFilter(f"person.last_name LIKE '%{filter_str.upper()}%'")

    def open_staff_window(self):
        self.staff_window = StaffWindow()
        self.staff_window.show()
