# d = {}
# print(d)
# print(type(d))
# # ? Key can be immutable and value can be immutable and mutabble
# d = {'a': 5, 'b': 10}
# # ? Tapel is immutable
# print(d["a"])
# d = {(1, 2, 3): 5}
# print(d)
# d = {'a': 5, 'a': 10}
# print(d['a'])
# d['a'] = 20
# print(d['a'])
# d['c'] = 2
# print(d)
# print(d.get('z'))
# ? d.Keys()
# ? d.values()
# ? d.items()
# print(d.keys())
# print(type(d.keys()))
# print(list(d.keys()))
# print(d.values())
# print(d.items())
# print(list(d.items()))
#! Part 2 dictionery
# d = {'b' : 5, 'a' : 10, 'c' : 20}
# del d['a']
# print(d)
# ? ----------------------------------------------------------------
# x = d['c']
# del d['c']
# d['x'] = x
# print(d)
# ? ----------------------------------------------------------------
# l = [1, 5, 2, 0, 7]
# l = sorted(l)  #? This has alphabetical and order
# n = sorted(l, reverse=True)
# print(l)
# print(n)
# d = {'b': 50, 'a': 10, 'c': 20}
# print(sorted(d.keys()))
# print(sorted(d.values()))
# print(sorted(d.values(), reverse=True))
# d = dict([('a', 5), ((1, 2), 10), ('c', 25)])
# print(d)
# d = dict(a=5, d=10, k=43) #? کلید ها یکتا باشن
# print(d)
d = {x : x**2 for x in range(10)}
print(d)
# d = {
    # 169: {"name": "arshan", "age": 25},
    # '172': {"name": "reza", "age": 214},
    # 550: {'a': [1, 2]}
# }
# print(d[550]['a'][0])
# print(d)
#ذ     ? Dictionery is mutable
# print(d[172]['name'][0]) #? برای لیستم همینطور
# ? Dictionery = maping or negash
# print(len(d))
# ? In dictionery don't have * and +
# print(169 in d)
# d = {'a': 5, 'b': 5}
# print(d == {'a': 5, 'b': 5}) #?and it has (is)
# ? Dictionery has is and copy
# k = ['a', 'b', 'c']
# v = [1, 2 , 3]
# i = zip(k, v)
# print(i)
# print(list(i))
# d = dict(zip(k, v))
# print(d)