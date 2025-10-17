# #! مجموعه یا ست
# s = {1, 2, 3, 4,4,4, 5}
# print(id(s))
#? s == mutable
# print(s)
# s.add('1')
# print(s)
# print(s)
# t = (1,)
# print(id(t))
# t = t + ("3",)
# print(id(t))
# print(t)
#? In set we don't have organized
# s = {""}
# i = input("Name: ")
# x = input("Name: ")
# z = input("Name: ")
# s.add(i)
# s.add(x)
# s.add(z)
# print(s)
# s = {}
# print(s)
# print(type(s))
# s = {"reza", 4.36}
# print(s)
# print(type(s))
# s = set()
# print(s)
# print(type(s))
# s = set("arshan shiri") #? برای لیستم اینطوری
# print(s)
#? In list didn't have mutable
# s.update({1,2,2,3})
# print(s)
# s.add((1,2))
# print(s)
# s.update((1,2))
# print(s)
# s.update((['a', 'b', 'c']))
# print(s)
# s.remove('reza')
# s.discard('!') #? خطا نمیده وقتی چیزی حذف شده که توی اون مجموعه نیست
# print(len(s)) #? سایز بعد از حذف رقم تکراری معلومه؟
# #? (in), (is), (==) in set
# print(1 in s)
# #! Part 2 set
# p = {3, 9, 15, 12, 6, 18}
# q = {12, 6, 18, 10, 4, 16, 2, 8, 14}
# print(p  - q) #? چیز هایی که پی داره که کیو نداره
# print(p.difference(q))
# print(p | q) #? جمع
# print(q | p)
# print(p.union(q))
# #? و اشترکاشون
# print(p & q) #? Don't importent organized here
# print(p.intersection(q))
# #? Don't importent organized here
# print(p ^ q) #? print(( q | p ) - ( q & p )) or print(( q - p ) | ( p - q ))
# print(p.symmetric_difference(q))
# a = {40, 50, 20, 10 , 30, 60}
# b = {10 , 30, 60}
# print(p < q) #? زیر مجموعه
# print(a > b)
# print(a.issuperset(b)) #? a > b
# print(b.issubset(a)) #? b > a
