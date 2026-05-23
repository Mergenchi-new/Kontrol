from abc import ABC, abstractmethod

class User(ABC):
    """ТЗ боюнча Абстракттуу класс"""
    @abstractmethod
    def login(self):
        pass

class Person(User):
    """Базалык класс (Инкапсуляция деңгээлдери менен)"""
    def __init__(self, user_id, name, role, balance, password, email):
        self.id = user_id
        self.name = name                 # Публичный атрибут
        self.role = role
        self._balance = balance           # Защищённый атрибут
        self.__password = password       # Приватный атрибут
        self.email = email

    def login(self):
        return f"{self.name} системага ийгиликтүү кирди."

    # Приваттуу паролду алуу үчүн коопсуз метод (getter)
    def get_password(self):
        return self.__password