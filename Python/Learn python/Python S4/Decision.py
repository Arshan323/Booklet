# mark = int(input("Mark: "))
# if mark < 10:
#     print("reject")
#     print("*" * 20)
# else:
#     print("Accepted")
#     print("*" * 20)
# # print(bool(55<10))
# if False:
# print("b")
# print("End")
# if mark <= 20 and mark >= 15: #? 20 <= mark >= 15
#     print("A")
# elif mark < 15 and mark >= 10:
#     print("B")
# elif mark < 10 and mark >= 5:
#     print("C")
# elif mark < 5 and mark >= 0:
#     print("D")
# else:
#     print("Wrong? ")
#? We have a if elif have to beetween the if and else and we have a else in finish
#! Part 2
# x = int(input("x: "))
# if x > 5:
#     print("Yes!")
# elif x == 7:
#     print("Hi")
# else:
#     print("No!")
# if x == 7:
#     print("a")
# if x > 10:
#     print("Accepted!")
#     if 15 <= x <= 20:
#         print("A")
#     elif 10 < x < 15:
#         print('B')
# else:
#     print("Reject!")
# y = 10
# x = 10 + 2 if y<20 else 5
# print(x)
#? ---------------------------
# x = int(input())
# if x % 2 == 0:
#     print("This number is even")
# else:
#     print("This number is odd")
#? ---------------------------
x = int(input("x: "))
y = int(input("y: "))
z = int(input("z: "))
mi = x
if y < mi:
    mi = y
if z < mi:
    mi = z
print(mi)