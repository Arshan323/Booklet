def student_generator(students: list):
    for student in students:
        yield students


students = [1, 2, "ali"]

# iter

print(next(student_generator(students)))
print(student_generator(students))
