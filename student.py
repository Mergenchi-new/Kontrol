from base import Person
from db_manager import db_manager

class Student(Person):
    def __init__(self, user_id, name, balance=0.0, password="123", email=""):
        super().__init__(user_id, name, "Student", balance, password, email)

    # Полиморфизм: Ар башка класс үчүн өзгөчөлөнгөн метод
    def get_info(self):
        return f"Студент: {self.name}, ID: {self.id}, Баланс: {self._balance} сом"

    # Магикалык методдор
    def __str__(self):
        return f"Студент: {self.name}"

    def __repr__(self):
        return f"Student(id={self.id}, name='{self.name}')"

    def __eq__(self, other):
        """Эки студенттин IDси боюнча салыштыруу"""
        if not isinstance(other, Student):
            return False
        return self.id == other.id

    @classmethod
    def from_string(cls, data_str):
        """Тексттен объект түзүүчү класс методу (Формат: 'Асан,1500,pas123,asan@mail.com')"""
        parts = data_str.split(',')
        name = parts[0].strip()
        balance = float(parts[1].strip())
        password = parts[2].strip()
        email = parts[3].strip()
        
        # Базага сактоо
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (name, role, balance, password, email) VALUES (?, 'Student', ?, ?, ?)",
                (name, balance, password, email)
            )
            new_id = cursor.lastrowid
            conn.commit()
        
        return cls(new_id, name, balance, password, email)