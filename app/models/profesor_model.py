from app.config.database import Database

class ProfesorModel:
    def __init__(self):
        self.db = Database()
        self.table_name = "profesor"

    def get_all(self):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                sql = f"SELECT * FROM {self.table_name} WHERE activo = 1 ORDER BY profesor_id DESC"
                cursor.execute(sql)
                result = cursor.fetchall()
                return result
        finally:
            connection.close()

    def get_by_id(self, profesor_id):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                sql = f"SELECT * FROM {self.table_name} WHERE profesor_id = %s"
                cursor.execute(sql, (profesor_id,))
                result = cursor.fetchone()
                return result
        finally:
            connection.close()

    def create(self, nombre, apellido, dni, email, telefono, especialidad, titulo_academico):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                sql = f"""INSERT INTO {self.table_name} 
                         (nombre, apellido, dni, email, telefono, especialidad, titulo_academico) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (nombre, apellido, dni, email, telefono, especialidad, titulo_academico))
                connection.commit()
                return cursor.lastrowid
        finally:
            connection.close()

    def update(self, profesor_id, nombre, apellido, dni, email, telefono, especialidad, titulo_academico):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                sql = f"""UPDATE {self.table_name} 
                         SET nombre=%s, apellido=%s, dni=%s, email=%s, telefono=%s, 
                         especialidad=%s, titulo_academico=%s 
                         WHERE profesor_id=%s"""
                cursor.execute(sql, (nombre, apellido, dni, email, telefono, especialidad, titulo_academico, profesor_id))
                connection.commit()
                return True
        finally:
            connection.close()

    def delete(self, profesor_id):
        connection = self.db.get_connection()
        try:
            with connection.cursor() as cursor:
                sql = f"UPDATE {self.table_name} SET activo = 0 WHERE profesor_id = %s"
                cursor.execute(sql, (profesor_id,))
                connection.commit()
                return True
        finally:
            connection.close()