from loguru import logger


from PySide6.QtWidgets import QDialog, QDataWidgetMapper



from ui_files.ui_family_window import Ui_familyDialog

from models import FamilyModel


class FamilyWindow (QDialog):
    def __init__(self):
        super().__init__()
        self.ui_family = Ui_familyDialog()
        self.ui_family.setupUi(self)
        self.set_button_bindings()
        self.set_mapper()


    def set_mapper(self):
        self.mapper = QDataWidgetMapper()
        self.mapper.setSubmitPolicy(QDataWidgetMapper.SubmitPolicy.ManualSubmit)
        self.family_model = FamilyModel()
        self.mapper.setModel(self.family_model)
        self.mapper.addMapping(self.ui_family.te_parent,1)
        self.mapper.addMapping(self.ui_family.te_parent_address,2)
        self.mapper.addMapping(self.ui_family.te_wife,3)
        self.mapper.addMapping(self.ui_family.te_wife_address,5)
        self.mapper.addMapping(self.ui_family.le_wife_tel,4)
        self.mapper.addMapping(self.ui_family.te_children,6)


    def set_button_bindings(self):
        self.ui_family.btn_save.clicked.connect(self.save_all)
        self.ui_family.btn_cancel.clicked.connect(self.close)

    def add_new_family(self):
        self.family_model.insertRow(self.family_model.rowCount())
        self.mapper.toLast()

    def save_all (self):
        logger.debug(self.mapper.submit())
        self.family_model.submitAll()
        logger.debug(self.family_model.lastError())
        self.close()



    



