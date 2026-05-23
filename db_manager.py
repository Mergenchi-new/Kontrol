import sqlite3

class DBManager:
    def __init__(self, db_name="academy.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Колдонуучулар таблицасы
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    role TEXT NOT NULL,
                    balance REAL DEFAULT 0.0,
                    password TEXT NOT NULL,
                    email TEXT
                )
            ''')
            # Курстар таблицасы
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS courses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL
                )
            ''')
            # Студенттерди курска жазуу таблицасы
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS student_courses (
                    student_id INTEGER,
                    course_id INTEGER,
                    PRIMARY KEY (student_id, course_id)
                )
            ''')
            conn.commit()

db_manager= DBManager()