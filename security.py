import time
from functools import wraps

def log_action(func):
    """Иш-аракеттерди жана аткарылуу убактысын логдоочу декоратор"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"\n[LOG] '{func.__name__}' методу аткарылды. Убактысы: {execution_time:.4f} сек.`")
        return result
    return wrapper

def admin_required(func):
    """Колдонуучунун администратор экенин текшерүүчү декоратор"""
    @wraps(func)
    def wrapper(current_user, *args, **kwargs):
        # Субъекттин ролун же укугун текшерүү
        if getattr(current_user, 'role', '').lower() != 'admin':
            print("\n[КАТА] Кирүүгө тыюу салынды: Бул амалды аткаруу үчүн Администратор укугу керек!")
            return None
        return func(current_user, *args, **kwargs)
    return wrapper