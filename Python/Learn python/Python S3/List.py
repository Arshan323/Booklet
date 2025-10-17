# name = "arshan"
# fizik = 10
# riazi = 15
# zaban = 20

# name2 = "ali"
# fizik2 = 10
# riazi2 = 15
# zaban2 = 20

# daneshjo = ["reza", "dolati", 10, 15, 20]
# daneshjo = ["reza", "dolati", 10, 15, 20,[1, 2, 3]]
# daneshjo = [1, 5, 9, "arshan"] # 0 1 2 3

# number = list("arshan")
# s = "a r s h a n s h i r i"
# ch = s.split(' ')

# daneshjo = [1, 5, 9, "arshan"]
# print(daneshjo,"\n",type(daneshjo))
# print(number,"\n",type(number))
# print(ch,"\n",type(ch))
# print(daneshjo[0])
# print(daneshjo * 2)
# print(daneshjo + ['a', 'b'])
#? mutable
#? immutable
# x = 3332 # immutable
# s = "fdlkdk" # immutable
# d = daneshjo
# z = daneshjo
# d[1] = 10
# print(d)
# print(d == z)
# m = [1, 9, 5, "arshan"]
# n = [1, 5, 9, "arshan"]
# print(m == n)
# print(1 in m)
# print('arshan' in m)
# s = "arshan shiri"
# print(s == "a")
# print(s == "arshan shiri")
#? (in) and (==) is at string
#! Part 2 List
l1 = [1, 2, 3]
l2 = l1
print(l1 == l2)
# print(id(l1))
# print(id(l2))

x = 5
x2 = x
# print(id(x))
# print(id(x2))
x2 += 1
# print(id(x2))
# print(id(x))
# l2[0] = 0
# print(l1)
# print(id(l1))
# print(id(l2))
# l1 = [1, 2, 3]
# l2 = l1[:]
# print(id(l1))
# print(id(l2))
# l2[0] = 0
# print(l1)
# l1 = [1, 2, 3]
# l2 = l1.copy()
# print(id(l1))
# print(id(l2))
# l2[0] = 0
# print(l1)
# x = [1, 2 , ['a', 'b']]
# print(x)
# print(x[2])
# x = [1, 2, ['a', 'b'], 3]
# print(x[2][0])
# x = [1, 2, ['a', [1.1, 2.2], 'b'], 3]
# print(x[2][1])
# print(x[2][1][0])
# x = [1, 2, ["arshan", "shiri"]]
# print(x[2][0][0])
# l1 = [1, 2, ['a', 'b']]
# l2 = l1.copy()
# print(id(l1))
# print(id(l2))
# l2[2][0] = 0
# print(l1)
# print(l2)
#? Shallow copy <- کپی سطحی
#? Deep copy <- کپی عمیغ
# import copy

# l1 = [1, 2, ['a', 'b']]
# l3 = copy.copy(l1) # کپی سطحی
# l2 = copy.deepcopy(l1) # کپی عمیغ

# print(id(l1))
# print(id(l2))

# l2[2][1] = '0'
# print(l1)
# print(l2)
#! Part 3 List
l = [1, 2, 3, 4, 5, 6]
# l.append(8)
# print(l)
# l.append([10, 11])
# print(l)
# print(l[2:5])
# l[2:5] =  ['a', 'b', 'c']
# print(l)
# print(l[2:5])
# l[2:5] =  ['a']
# print(l)
# print(l[2:5])
# l[2:5] =  ['a', 'b', 'c', 'd', 'e']
# print(l)
# print(l[2:5])
# l[2:5] =  []
# del l[4] # []
# print(l) 
# del l
# l = [1, 2, 3, 4, 5, 6]
# print(len(l))
# print(l[len(l) - 1])
a, b, c = [1, 2, 3]
print(a)
a, b, *c = [1, 2, 3, 4, 5]
print(c)
*a, b, c = [1, 2, 3, 4, 5]
print(a)
a, *b, c = [1, 2, 3, 4, 5]
print(b)

