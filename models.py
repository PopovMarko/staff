from loguru import logger

from PySide6.QtSql import  QSqlRelationalTableModel, QSqlRelation, QSqlTableModel, QSqlQueryModel


class FamilyModel(QSqlTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('family')
        self.setEditStrategy(self.EditStrategy.OnManualSubmit)
        self.select()

class PersonModel(QSqlRelationalTableModel):
    def __init__(self):
        super().__init__()
        self.setJoinMode(self.JoinMode.LeftJoin)
        self.setTable('person')
        self.setRelation(6, QSqlRelation('military_id', 'id', 'number'))
        self.setRelation(7, QSqlRelation('combatant_id', 'id', 'number'))
        # self.setRelation(8, QSqlRelation('orders', 'id', 'number'))
        # self.setRelation(9, QSqlRelation('orders', 'id', 'number'))
        self.setRelation(8, QSqlRelation('passport', 'id', 'number'))
        self.setRelation(14, QSqlRelation('family', 'id', 'id'))
        # self.setRelation(17, QSqlRelation('orders', 'id', 'number'))
        # self.setRelation(19, QSqlRelation('orders', 'id', 'number'))
        # self.military_id_model = self.relationModel(6)
        self.family_related_model = self.relationModel(14)
        self.select()

class MissionsModel(QSqlQueryModel):
    def __init__(self):
        super().__init__()

    def setFilter(self, person_id):
        self.setQuery(f"SELECT\
                missions.start_date, missions.end_date, missions.content, orders.order_date, orders.number\
                FROM person_missions join  missions\
                ON person_missions.mission_id = missions.id\
                LEFT OUTER JOIN orders\
                ON missions.mission_order = orders.id\
                where person_missions.person_id = {person_id}")


class TreatmentModel(QSqlTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('treatments')
        self.setEditStrategy(self.EditStrategy.OnManualSubmit)
        self.select()

class VacationsModel(QSqlRelationalTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('vacations')
        self.setRelation(5, QSqlRelation('orders', 'id', 'number'))
        self.setEditStrategy(self.EditStrategy.OnManualSubmit)
        self.select()

class OrdersModel(QSqlTableModel):
    def __init__(self):
        super().__init__()
        self.setTable('orders')
        self.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
        self.select()

# class OrdersPersonModel(QSqlRelationalTableModel):
#     def __init__(self):
#         super().__init__()
#         self.setTable('person_orders')
#         self.setRelation(1, QSqlRelation('orders', 'id', 'content'))
#         self.setRelation(0, QSqlRelation('person', 'id', 'last_name'))
#         self.related_orders_model = self.relationModel(1)
#
#         self.select()
class OrdersPersonModel(QSqlQueryModel):
    def __init__(self, person_id):
        super().__init__()
        self.setQuery(f"""
                      SELECT * FROM orders JOIN person_orders 
                      ON orders.id = person_orders.order_id 
                      WHERE person_orders.person_id = {person_id}
                      """)

class StaffModel(QSqlQueryModel):
    def __init__(self):
        super().__init__()
        self.setFilter()

    def setFilter(self, filter_string = 'staff.name LIKE "%%"'):
        self.filter_string = filter_string
        self.setQuery(f"""SELECT 
                      staff."id",
                      staff."name",
                      staff."full_name",
                      staff."tariff",
                      staff."vos_code",
                      staff."staff_rank",
                      staff."category",
                      staff."person_id",
                      person.last_name,
                      person.name,
                      person.surname
                      FROM 
                      staff LEFT JOIN person  
                      ON staff."person_id"=person.id
                      WHERE {self.filter_string};""")

    def setData(self, index, data):
        staff_id = self.data(self.index(index.row(), 0), 0)
        field_name = self.record().fieldName(index.column())
        self.setQuery(f"UPDATE staff SET {field_name} = {data} where id = '{staff_id}';")
        self.setFilter(self.filter_string)
        
