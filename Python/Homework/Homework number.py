# ---------------  1 --------------  
# C = 2pr
# A = pr^2
s = float(input('Radius = '))
P = 3.14
from math import pi
print('Area =', round((s * s) * pi, 2))
print('Environment =', round(s * 2 * pi, 2))

#! ------------------------------------

# --------------- 2 -------------------
x = float(input('Enter number = '))
print('Number ** 2 =', x ** 2)
print('Number ** 3 =', x ** 3)

#! -----------------------------------

# -------------- 3 ----------------------
a = float(input('Enter Eq number = '))
b = float(input('Enter Eq number 2 = '))
print('Number ^ Number 2 =', a ** b)

#! -----------------------------------

# -------------- 4 -------------------------
z = float(input('Enter averge number = '))
v = float(input('Enter averge number 2 = '))
n = float(input('Enter averge number 3 = '))
print('Averge =', round((z + v + n) / 3, 2))
