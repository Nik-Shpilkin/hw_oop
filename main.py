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

#Проверка Задания 3
print("\n--- Проверка сравнения ---")
student1 = Student('Петя', 'Иванов', 'М')
student2 = Student('Вася', 'Петров', 'М')
student1.grades = {'Python': [8, 9]}
student2.grades = {'Python': [5, 6]}

print(student1 > student2)
print(student1 < student2)
print(student1 == student2)

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')
lecturer1.grades = {'Python': [10, 10]}
lecturer2.grades = {'Python': [7, 8]}

print(lecturer1 > lecturer2)
print(lecturer1 < lecturer2)
print(lecturer1 == lecturer2)
print()
reviewer = Reviewer('Some', 'Buddy')
print(reviewer)

print("\n--- Проверка лектора и проверяющего ---")
lecturer = Lecturer('Some', 'Buddy')
lecturer.grades = {'Python': [9.9]}
print(lecturer)

print("\n--- Проверка студента ---")
some_student = Student('Ruoy', 'Eman', 'your_gender')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades = {'Python': [9, 10]}
print(some_student)