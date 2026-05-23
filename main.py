import sys
from db_manager import db_manager
from student import Student
from teacher import Teacher
from admin import Admin
from course import Course
from security import log_action, admin_required
from validators import Validators

# Тесттик колдонуучуларды түзүү (Симмуляция)
current_admin = Admin(1, "Ильяс (Админ)", "admin123", "admin@academy.kg")
current_student = Student(2, "Айбек (Студент)", 500.0, "stud123", "aibek@mail.ru")

@log_action
@admin_required
def delete_course_from_db(current_user, course_id):
    """Декораторлорду текшерүү үчүн куралган өчүрүү функциясы"""
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        conn.commit()
    print(f"\n[ИЙГИЛИКТҮҮ] ID {course_id} болгон курс өчүрүлдү.")

def add_student():
    print("\n--- Студент кошуу (from_string классы аркылуу) ---")
    data = input("Маалыматты киргизиңиз (Аты,Баланс,Пароль,Email): ")
    try:
        # ТЗдагы үлгү: Асан,2000,pass,asan@gmail.com
        parts = data.split(',')
        if not Validators.validate_email(parts[3].strip()):
            print("[КАТА] Email формат туура эмес!")
            return
        student = Student.from_string(data)
        print(f"[ИЙГИЛИКТҮҮ] Жаңы студент түзүлдү: {student.get_info()}")
    except Exception as e:
        print(f"[КАТА] Маалымат киргизүүдө ката кетти: {e}")

def create_course():
    title = input("Курстун атын киргизиңиз: ")
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO courses (title) VALUES (?)", (title,))
        conn.commit()
    print(f"[ИЙГИЛИКТҮҮ] '{title}' курсу базага кошулду.")

def register_student_to_course():
    student_id = input("Студенттин IDсин киргизиңиз: ")
    course_id = input("Курстун IDсин киргизиңиз: ")
    try:
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
            conn.commit()
        print("[ИЙГИЛИКТҮҮ] Студент курска жазылды.")
    except Exception as e:
        print(f"[КАТА] Балким студент мурун эле жазылган же ката кирди: {e}")

def view_courses():
    print("\n--- Курстардын тизмеси жана Студенттердин саны (__len__) ---")
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title FROM courses")
        rows = cursor.fetchall()
        for row in rows:
            course = Course(row[0], row[1])
            # __len__ магикалык методу ушул жерде иштейт (len(course))
            print(f"ID: {course.id} | {course} | Катталган студенттердин саны: {len(course)}")

def test_mixins():
    print("\n--- Мугалим Mixin жана Көптүк мурастоо Текшерүү ---")
    teacher = Teacher(9, "Улан Мугалим", 0.0, "tech1", "ulan@tech.kg")
    print(teacher.get_info())
    teacher.send_notification("Эртең саат 10:00до сынак болот!")
    teacher.log_status()

def main():
    while True:
        print("\n===== ACADEMY MANAGEMENT SYSTEM (КОНСОЛЬ) =====")
        print("1. Жаңы Студент кошуу (Тексттен талдоо + Валидация)")
        print("2. Жаңы Курс түзүү")
        print("3. Студентти курска жазуу")
        print("4. Курстарды жана студенттердин санын көрүү (__len__ сыноо)")
        print("5. Көптүк мурастоону текшерүү (Teacher Mixins)")
        print("6. АДМИН катары курсту өчүрүү (@admin_required сыноо)")
        print("7. СТУДЕНТ катары курсту өчүрүүгө аракет кылуу")
        print("0. Программадан чыгуу")
        
        choice = input("Тандооңузду киргизиңиз: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            create_course()
        elif choice == "3":
            register_student_to_course()
        elif choice == "4":
            view_courses()
        elif choice == "5":
            test_mixins()
        elif choice == "6":
            c_id = input("Өчүрүлө турган курстун IDсин жазыңыз: ")
            delete_course_from_db(current_admin, c_id)
        elif choice == "7":
            c_id = input("Өчүрүлө турган курстун IDсин жазыңыз: ")
            delete_course_from_db(current_student, c_id)
        elif choice == "0":
            print("Программа аяктады. Саламатта калыңыз!")
            sys.exit()
        else:
            print("Тандоо ката! Кайра аракет кылыңыз.")

if __name__ == "__main__":
    main()