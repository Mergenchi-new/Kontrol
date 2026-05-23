from db_manager import db_manager

class Course:
    def __init__(self, course_id, title):
        self.id = course_id
        self.title = title

    def __str__(self):
        return f"Курс: {self.title}"

    def __len__(self):
        """Магикалык метод: Курстагы студенттердин санын кайтарат"""
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM student_courses WHERE course_id = ?", (self.id,))
            count = cursor.fetchone()[0]
        return count