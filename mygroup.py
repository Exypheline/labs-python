
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Елена",
        "surname": "Козлова",
        "exams": ["Математика", "Физика", "Информатика"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Дмитрий",
        "surname": "Волков",
        "exams": ["История", "Обществознание", "Русский язык"],
        "marks": [5, 4, 3]
    }
]


def print_students(students):
    """Вывод списка всех студентов в виде таблицы."""
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(35), "Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15),
              student["surname"].ljust(10),
              str(student["exams"]).ljust(35),
              str(student["marks"]).ljust(20))


def filter_by_average_mark(students, threshold):
    """Вывод студентов, средний балл которых строго выше threshold."""
    print("\nСтуденты со средним баллом выше", threshold, ":")
    print("Имя".ljust(15), "Фамилия".ljust(10), "Средний балл".ljust(15))
    found = False
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg > threshold:
            print(student["name"].ljust(15),
                  student["surname"].ljust(10),
                  ("%.2f" % avg).ljust(15))
            found = True
    if not found:
        print("Нет студентов с таким средним баллом.")


print("Список всех студентов:")
print_students(groupmates)

try:
    threshold = float(input("\nВведите средний балл для фильтрации: "))
    filter_by_average_mark(groupmates, threshold)
except ValueError:
    print("Ошибка: введите число.")