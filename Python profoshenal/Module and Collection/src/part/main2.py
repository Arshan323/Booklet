from collections import namedtuple


def getIput():
    numbers = int(input("Enter a number: "))
    return numbers


def f1(numbers: int, students):
    try:
        output = {}
        for i in range(0, numbers, 1):
            print(f"student {i + 1}")
            output[f"student {i + 1}"] = [input("name"), int(input("age"))]
            return output
    except Exception as e:
        print("thats problem")


student = namedtuple('Student', ["name", "age"])

student1 = student("ali", 22)

print(student1)
numbers = getIput()
resualt = f1(numbers, student1)

print(resualt, sep="_", end="\n", flush=False)
