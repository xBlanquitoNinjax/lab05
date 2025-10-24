import pymysql.cursors
import os

class Database:
    def get_connection(self):
        return pymysql.connect(
            host=os.getenv('DB_HOST', 'db'),
            user=os.getenv('DB_USER', 'usuario'),
            password=os.getenv('DB_PASS', 'password'),
            database=os.getenv('DB_NAME', 'universidad'),
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )