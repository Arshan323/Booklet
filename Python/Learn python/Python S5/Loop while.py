# word = 0
# while word <= 10:
# print("hello")
# while True: #? 1 , 3
# print("hello")
# while word <= 10:
#     print("hello")
#     word += 1
#! Example of loop while
# n = int(input("x: "))
# while n < 100:
#     if n % 2 == 0:
#         print(n)
#     n += 1
# ? ---------------
# n = 1
# while n < 1000:
#     if (n % 3 == 0) and (n % 7 == 0):
#         print(n)
#     n += 1
# ? ----------------------------------
# row = 1
# n = int(input("rows: "))
# while row <= n:
# print("*" * row)
# row += 1
# ? ---------------------
# n = int(input("rows: "))
# while n >= 1:
#     print("*" * n)
#     n -= 1
# print("*" * n)
# ? -----------------
# n = int(input("number: "))
# i = 1
# l = []
# while i <= n:
#     if n % i == 0:
#         l.append(i)
#     i += 1
# print(l)
# ? 12 -> 2, 3, 4, 6,1,12
# if sum(l) - n == n:
#     print("complete")
# else:
#     print("No")
# ? -----------------
# 1,1,2,3,5,8,13,21,34
# i = 1
# a, b = 0, 1
# while i <=20:
#     print(a)
#     a,b = b, a+b
#     i += 1
#! break , continue and else
i = 1
# while i<=100:
#     print(i)
#     if i == 5:
#         break
#     i += 1
# print("*" * 10)
# ? -------------
# m = float("inf")
# while True:
#     n = float(input("n = "))
#     if n < m:
#         m = n
#     s = input("Do you continue? ")
#     if s.lower() == "no":
#         break
# print(m,"is smallest number")
# ? --------------------------------
# i = 0
# while i < 10:
#     i += 1
#     if i% 3 == 0:
#         continue
#     print(i)
# else:
#     print("ok")
# #? --------------------------------
# n = int(input("n = "))
# i = 2
# if n > 1:
#     while i<(n//2) + 1:
#         if n%i==0:
#             print(n, "is not a prime number")
#             break
#         i +=1
#     else:
#         print(n, "is a prime number")
# else:
#     print(n, "is not a prime number")
# ? pass == ردکردن
#! Nested loop
# ? Loop 1
# i = 1
# while i<=10:
#     #? loop 2
#     j = 1
#     while j<=10:
#         print("\t",j)
#         j+=1
#     print(i)
# i+=1
# ?--------------------------------------------------
# l = ["arshan", "reza", "farhad", 'ali']
# i = 0
# while i < len(l):
#     s = l[i]
#     j = 0
#     while j < len(s):
#         if j % 2 == 0:
#             print(s[j].upper(),end="")
#         else:
#             print(s[j],end="")
#         j+=1
#     print()
#     i+=1
# ? ----------------------------------------------------------------
# i= 1
# while i <=10:
#     j = 1
#     while j<=10:
#         print(i*j,end="\t")
#         j +=1
#     print()
#     i+=1
# ? ----------------------------
# i = 1
# while i <= 5:
#     j = 1
#     while j <=i:
#         print("*",end="")
#         j+=1
#     print()
#     i +=1




