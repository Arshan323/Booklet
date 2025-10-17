import src.part.main2
from src.part.main import students, student_generator
from src.part.main2 import getIput, f1

print("\n\n p1 \n\n")
student_generator(students)
print(next(student_generator(students)))

print("\n-------------------------------------------------\n")

print("\n\n p2 \n\n")

numbers = getIput()
f1(numbers, src.part.main2.student)
