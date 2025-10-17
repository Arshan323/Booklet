from collections import namedtuple, OrderedDict, defaultdict

class Student:
    total_students = 0
    student = namedtuple("student", ["first_name", "last_name", "age", "student_id", "reshte"])
    students = OrderedDict()
    group = defaultdict(list)

    def __init__(self, fname, lname, age, student_id, reshte):
        self.age = age
        self.student_id = student_id
        self.first_name = fname
        self.last_name = lname
        self.reshte = reshte
        student = Student.student(fname, lname, age, student_id, reshte)
        Student.students[(self.first_name, self.last_name)] = student
        Student.StudentCounter()
        Student.add_to_group(self.first_name, self.last_name, self.reshte)

    @classmethod
    def StudentCounter(cls):
        cls.total_students += 1

    @staticmethod
    def validate_student_id(student_id, age):
        if student_id > 11111111111 and age > 15:
            print("it's true")
        else:
            raise Exception("this student id isn't true")

    @staticmethod
    def add_to_group(first_name, last_name, reshte):
        Student.group[reshte].append((first_name, last_name))

    def generator(self):
        yield self.first_name, self.last_name

    def show(self):
        t = self.generator()
        print(next(t))

# نمونه‌ای از استفاده
student1 = Student("Ali", "Rezaei", 20, 12345678901, "Computer Science")
print(student1.StudentCounter())
