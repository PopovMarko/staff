from loguru import logger

from PySide6 import QtSql

class Database ():

    def create_connection(self):
        db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
        db.setDatabaseName('staff.db')
        db.open()
        query = QtSql.QSqlQuery()
        query.exec("""
                   CREATE TABLE IF NOT EXISTS staff (
                   id TEXT PRIMARY KEY, 
                   name TEXT,
                   full_name TEXT,
                   tariff TEXT,
                   vos_code TEXT,
                   staff_rank TEXT,
                   category TEXT,
                   person_id INTEGER,
                   FOREIGN KEY (person_id) REFERENCES person (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS person (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT,
                   surname TEXT,
                   last_name TEXT,
                   rank TEXT,
                   callsign TEXT,
                   military_id INTEGER,
                   combatant_id INTEGER,
                   passport INTEGER,
                   tax_no INTEGER,
                   telephone_no TEXT,
                   birth_date DATE,
                   birth_place TEXT,
                   education TEXT,
                   family INTEGER,
                   sex TEXT,
                   blood_type TEXT, 
                   person_photo BLOB,
                   FOREIGN KEY (military_id) REFERENCES military_id (id),
                   FOREIGN KEY (combatant_id) REFERENCES combatant_id (id),
                   FOREIGN KEY (family) REFERENCES family (id),
                   FOREIGN KEY (passport) REFERENCES passport (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS orders (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   order_date DATE,
                   number TEXT,
                   author TEXT,
                   content TEXT,
                   UNIQUE (order_date, number, author)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS military_id (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   serial TEXT,
                   number TEXT,
                   issue_date DATE,
                   issue_department TEXT,
                   serv_type TEXT,
                   engage_dep TEXT,
                   engage_date DATE,
                   dismiss_date DATE  
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS passport (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   serial TEXT,
                   number TEXT,
                   issue_date DATE,
                   issue_department TEXT  
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS combatant_id (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   serial TEXT,
                   number TEXT,
                   issue_date DATE  
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS missions (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   start_date DATE,
                   end_date DATE,
                   mission_order INTEGER,
                   content TEXT,
                   FOREIGN KEY (mission_order) REFERENCES orders (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS vacations (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   person_id INTEGER,
                   start_date DATE,
                   end_date DATE,
                   vacation_type TEXT,
                   order_id INTEGER,
                   FOREIGN KEY (person_id) REFERENCES person (id)
                   FOREIGN KEY (order_id) REFERENCES orders (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS treatments (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   person_id INTEGER,
                   start_date DATE,
                   end_date DATE,
                   diagnosis TEXT,
                   solution TEXT,
                   epicrisis BLOB,
                   FOREIGN KEY (person_id) REFERENCES person (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS family (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   parents TEXT,
                   parents_address TEXT,
                   wife TEXT,
                   wife_tel_no TEXT,
                   wife_address TEXT,
                   children TEXT  
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS person_missions (
                   mission_id INTEGER,
                   person_id INTEGER,
                   FOREIGN KEY (mission_id) REFERENCES missions (id),
                   FOREIGN KEY (person_id) REFERENCES person (id)
                   );""")
                   
        query.exec("""
                   CREATE TABLE IF NOT EXISTS service_periods (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  person_id INTEGER,
                  start_date DATE,
                  end_date DATE,
                  FOREIGN KEY (person_id) REFERENCES person (id)
                  );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS person_orders (
                   person_id INTEGER,
                   order_id INTEGER,
                   FOREIGN KEY (person_id) REFERENCES person (id),
                   FOREIGN KEY (order_id) REFERENCES orders (id)
                   );""")

        query.exec("""
                   CREATE TABLE IF NOT EXISTS weapons (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   person_id INTEGER,
                   name TEXT,
                   type TEXT,
                   number TEXT,
                   manufac_date DATE,
                   FOREIGN KEY (person_id) REFERENCES person (id)
                   );""")


        query.exec("""pragma FOREIGN_KEYS = ON;""")


