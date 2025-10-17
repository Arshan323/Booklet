#! 1
# x = int(input("Number? "))
# y = int(input("Number? "))
# for d in range(x+1,y):
#     print(d)
#! -------------------------
# x = int(input("Number? "))
# y = int(input("Number? "))
# ma = max(x, y)
# mi=min(x, y)
# while mi <= ma:
#     print(mi)
#     mi+=1
#? --------------------------------
x = int(input("Number? "))
y = int(input("Number? "))
ma = max(x, y)
mi=min(x, y)
for i in range(mi,ma+1):
    print(i)
#! -------------------------
#? 2----------------------------------------------------------------
# x = int(input("int number? "))
# y = int(input("int number? "))
# f = 1
# b = min(x, y)
# while f <= b:
#     if x%f == 0 and y%f == 0:
#         print(f)
#     f+=1
#? 3-----------------------------------------------------
# x = int(input("int number 2? "))
# y = int(input("int number 3? "))
# f = 1
# n = min(x, y)
# while f <= n:
#     if x%f == 0 and y%f == 0:
#         c = f
#     f+=1
# print(c)
#? 4-----------------------------------------------------
x = int(input("int number? "))
y = int(input("int number? "))
mi = min(x,y)
ma = max(x, y)
for i in range(1,mi+1):
    if (ma * i) % mi == 0:
        print(i)
        break
#? 5-----------------------------------------------------
# x = list(input("int number? "))
# print(len(x))
#? 6-----------------------------------------------------
# x = int(input("Satr? "))
# i = 1
# while i < x:
    # print("*"*i)
    # i+=1
#? 7 -----------------------------------------------------

