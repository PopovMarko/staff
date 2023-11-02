# from loguru import logger

from PySide6.QtSql import QSqlTableModel
from PySide6.QtWidgets import QDialog

from ui_files.ui_orders_window import Ui_orders_Dialog

from models import OrdersModel

class OrdersWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui_orders = Ui_orders_Dialog()
        self.ui_orders.setupUi(self)
        self.set_orders_table()
        self.set_button_bindings()

    def set_orders_table(self):
        self.orders_model = OrdersModel()
        self.ui_orders.tv_orders.setModel(self.orders_model)

    def set_button_bindings(self):
        self.ui_orders.btn_add.clicked.connect(self.add_order)
        self.ui_orders.btn_save.clicked.connect(self.save_all)
        self.ui_orders.btn_cancel.clicked.connect(self.close)
        self.ui_orders.le_search_order.textChanged.connect(self.change_orders_filter)

    def change_orders_filter(self, filter_text):
        self.orders_model.setFilter(f"orders.number LIKE '%{filter_text}%'")

    def add_order(self):
        self.orders_model.insertRow(self.orders_model.rowCount())

    def save_all(self):
        self.orders_model.submitAll()
