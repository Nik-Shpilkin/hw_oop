class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer)
                and course in self.courses_in_progress
                and course in lecturer.courses_attached):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка!'

    def get_average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return sum(all_grades) / len(all_grades)
        else:
            return 0

    def __str__(self):
        average = self.get_average_grade()
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {average}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}")

    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        return self.get_average_grade() < other.get_average_grade()
    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return sum(all_grades) / len(all_grades)
        else:
            return 0

    def __str__(self):
        average = self.get_average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {average}"

    def __eq__(self, other):
        return self.get_average_grade() == other.get_average_grade()

    def __lt__(self, other):
        return self.get_average_grade() < other.get_average_grade()

    def __gt__(self, other):
        return self.get_average_grade() > other.get_average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка!'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def avg_hw_grade(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    if all_grades:
        return sum(all_grades) / len(all_grades)
    else:
        return 0 


def avg_lecture_grade(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if all_grades:
        return sum(all_grades) / len(all_grades)
    else:
        return 0 
    
# --- Проверка Задания №4 ---
print("\n--- Проверка средних оценок ---")

# Создаем 2 студентов
s1 = Student('Никита', 'Шпилькин', 'М')
s2 = Student('Иван', 'Иванов', 'М')
s1.courses_in_progress += ['Python']
s2.courses_in_progress += ['Python']
s1.grades = {'Python': [8, 9]}
s2.grades = {'Python': [5, 6]}

# Создаем 2 лекторов
l1 = Lecturer('Петр', 'Петров')
l2 = Lecturer('Сергей', 'Сергеев')
l1.courses_attached += ['Python']
l2.courses_attached += ['Python']
l1.grades = {'Python': [10, 10]}
l2.grades = {'Python': [7, 8]}

# Вызываем  функции
print("Средняя оценка за ДЗ по Python:", avg_hw_grade([s1, s2], 'Python'))
print("Средняя оценка за лекции по Python:", avg_lecture_grade([l1, l2], 'Python'))
