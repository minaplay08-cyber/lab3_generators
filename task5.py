"""
Задача 6: Обработка данных студентов
"""

def task6_student_data():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 6: ОБРАБОТКА ДАННЫХ СТУДЕНТОВ")
    print("=" * 50)
    students = [
        {"name": "Анна", "age": 20, "grades": [4, 5, 4, 3], "group": "ПИН-231"},
        {"name": "Борис", "age": 19, "grades": [3, 4, 3, 5], "group": "ПИН-232"},
        {"name": "Виктор", "age": 21, "grades": [5, 5, 5, 5], "group": "ПИН-231"},
        {"name": "Галина", "age": 20, "grades": [4, 4, 3, 4], "group": "ПИН-233"},
        {"name": "Дмитрий", "age": 22, "grades": [3, 3, 4, 3], "group": "ПИН-232"}
    ]
    names = [student["name"] for student in students]
    print(f"1. Имена студентов: {names}")
    averages = [sum(student["grades"]) / len(student["grades"]) for student in students]
    print(f"\n2. Средние баллы: {averages}")
    older_names = [s["name"] for s in students if s["age"] > 20]
    print(f"\n3. Студенты старше 20 лет: {older_names}")
    good_students = [s["name"] for s in students if sum(s["grades"]) / len(s["grades"]) > 4.0]
    print(f"\n4. Студенты со средним баллом > 4.0: {good_students}")
    student_info = [f"{s['name']} ({s['group']}): {sum(s['grades'])/len(s['grades']):.2f}" for s in students]
    print(f"\n5. Информация о студентах:")
    for info in student_info:
        print(f" {info}")
    groups = {}
    for student in students:
        group = student["group"]
        if group not in groups:
            groups[group] = []
        groups[group].append(student["name"])
    print(f"\n6. Студенты по группам:")
    for group, members in groups.items():
        print(f" {group}: {members}")

if __name__ == "__main__":
    task6_student_data()