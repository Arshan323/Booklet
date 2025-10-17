#! Loop for
# l = [1,2,3,4,5,6,7,8,9]
# while i<len(l):
# print(l[i])
# i+=1
# ? ----------------------------------------------------------------
# list1 = [1, 2, 3, 4, 5, 6]
# s = "arshan"
# t = ("a", "b", "c")
# d = {"A": 1, "B": 2, "C": 3}
# for l in list1:
#     print(i)
# ? ----------------------------------------------------------------
# list1 = [23, 24, 25, 26]
# for c in list1:
#     print("-"*30)
#     print(chr(c))
# ? break , continue, else
# ? for in for in while
# list1 = [1, 2, 8, 9, 6, 7, 3, 6, 9]
# list2 = [14, 8, 10, 8, 3, 7, 9, 1, 0, 20]
# for i in list1:
#     for j in list2:
#         if i==j:
#             print(i)
# ? ------------------------------------
# for a in [[1,2,3],[4,5,6],[7,8,9]]:
#     print(a)
# ? ------------------------------------
# for a,b,*c in [[1,2,3],[4,5,6],[7,8,9]]:
# print(a,b,c)
# ? --------------------------------
# d = {"a": 4,"b": 5,"c": 3}
# for key, value in d.items(): #? value
# print(key,":",value)
#! range
# print(range(10))
# print(type(range(10)))
# print(list(range(10)))
# for i in range(2, 10, 2):
# print(i)
# ? ----------------------------------
# for i in range(-20, -150, -20):
# print(i)
# ? --------------------------------
# l = input("name: ")
# for i in range(0, len(l)):
# print(i,l[i])
# ? --------------------------------
# n = int(input("n: "))
# m = 1
# for i in range(1,n+1):
# m *=i
# print("f: ", m)
# ? -----------------------------------
# n = inpzut("n: ")
# for i in range(len(n) - 1, -1,-1):
#     print(n[i], end="")
# ? ---------------------------------------
# n = input("n: ")
# s = ""
# for i in range(len(n) - 1, -1,-1):
# s += n[i]
# x = int(s)
# print(x)
# ? ----------------------------------
# n = int(input("n: "))
# for i in range(1,n+1):
# for j in range(1,i+1):
# print(j,end='')
# print()
# ? --------------------------------
# n = int(input("n: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end='')
#     print()
# for i in range(n-1,0,-1):
#     print()
# for i in range(n-1,0,-1):
#     for j in range(1,i+1):
#         print(j,end='')
#     print()