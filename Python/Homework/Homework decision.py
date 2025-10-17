# number = input("Number? ")
# if number[-1] == '0': 
    # print("Yes")
# else:
    # print("No")
#? -----------------------
# x = int(input("Number? "))
# if x%5 == 0 and x%2 == 0:
#     print("Yes!")
# else:
#     print("No!")
#? -----------------------
#! ---------------------------
# x = input("Number 2? ")
# y = input("Number 3? ")
# z = input("Number 4? ")
# s = x==z if y==z else False
# v = True if x == y or x == z or y == z or z == x else False
# c = True if x != y and x != z and y != z and z != x else False
# if s:
#     print("motesavi azla")
# elif v:
#     print("motesavi saghayn")
# elif c:
#     print("moghtalef azla")
# else:
#     print("ghaemozavia")
#? ----------------------------
# x = float(input("Number 2? "))
# y = float(input("Number 3? "))
# z = float(input("Number 4? "))
# if x < y + z and y < x + z and z < x + y:
#     print("mosalas\n")
#     if x == y and y == z:
#         print("motesavi azla")
#     if x==y or y==z or x ==z:
#         print("motesavi saghein")
#     if x != y and x != z and y != z:
#         print("moghtalef azla")
#     if x**2 == y**2 + z**2 or y**2 == x**2 + z**2 or z**2 == y**2 + x**2:
#         print("ghaem zavie")
# else:
#     print("mosalas nist!")
#? ----------------------------
#! ---------------------------
# c = input("Charakter? ")
# if c.isnumeric():
#     print("This is a number")
#? ------------------------
c = input("Charakter? ")
if 48 <= ord(c) <= 57:
    print("number")
elif 65 <= ord(c) <= 90 or 97 <= ord(c) <= 122:
    print("alphabetical")
else:
    print("character ghas") 

