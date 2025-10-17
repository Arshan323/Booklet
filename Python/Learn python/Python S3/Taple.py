# Tapel چند تایی
t = (1, 2, 3, "arshan", [1, 2], (4, 5))
#? Tapel is (غیر قابل تغییر)
x = 1, 2, 3, "arshan", [1, 2], (4, 5)
print(type(t))
l = [1, 2, 3, (1, 2)]
#? Tapel is (list(+ , * , in , == , [] , [:] , len , (copy) ))
print(t + (1, 2, 3, "arshan"))
t[4][0] = 0
print(t)
l = []
print(l)
print(type(l))
x = ()
print(x)
print(type(x))
m = (1 + 2) - 1
print(type(m))
x = (1,)
y = tuple()
print(type(x))
print(y)
y = tuple("arshan")
print(y)
l = list(t)
l[0] = 0
print(type(l))
print(l)
t = tuple(l)
print(t)
x, y, m = (1, 2, 3)
t = (1, 2, 3)
x, y, m = (t) # list
x, y, *m = (1, 2, 3, 4) # list
print(m)
t = "ars"
x, y, z = t # (*)
print(t)
#? [:] -> کپی سطحی