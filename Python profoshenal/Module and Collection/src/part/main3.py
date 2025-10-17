from collections import OrderedDict

students = OrderedDict()

students[1001] = "ali"
students[1002] = "arshan"

print(students)

for key, value in students.items():
    print(f"{key}: {value}")
# --------------------------------------------------------
from collections import OrderedDict

student = OrderedDict()
numbers = int(input("Enter the number of students: "))
for i in range(numbers):
    name = input("Enter student name: ")
    nomre = float(input("Enter student nomre: "))
    student[name] = nomre
