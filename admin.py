# Базалык папканын ичине кошуп койсоңуз болот (models/admin.py)
from base import Person

class Admin(Person):
    def __init__(self, user_id, name, password="789", email=""):
        super().__init__(user_id, name, "Admin", 0.0, password, email)

    def get_info(self):
        return f"Администратор: {self.name}"