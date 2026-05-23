import re

class Validators:
    @staticmethod
    def validate_email(email):
        """Email даректин тууралыгын текшерүүчү статикалык метод"""
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, email))