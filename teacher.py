from base import Person
from mixins import NotificationMixin, LoggerMixin

class Teacher(Person, NotificationMixin, LoggerMixin):
    """ТЗ боюнча көптүк мурастоону колдонгон класс"""
    def __init__(self, user_id, name, balance=0.0, password="456", email=""):
        super().__init__(user_id, name, "Teacher", balance, password, email)

    # Полиморфизм
    def get_info(self):
        return f"Преподаватель: {self.name}, ID: {self.id}, Email: {self.email}"
    
    def __str__(self):
        return f"Мугалим: {self.name}"