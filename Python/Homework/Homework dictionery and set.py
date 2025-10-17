# mean = input("mean present? ")
# d = {"present": mean}
# print(d)
# s = {"present": "gift, now", "word": "the word"}
# x = input("word: ")
# print(s[x])

#! ---------------------------

# m = list("09166618189")
# n = list("09120329711")
# m = set(m)
# n = set(n)
# print(list(m ^ n))

#! ---------------------------

d = {}
x = input("Word: ")
# m = input("mean word1: ")
# m2 = input("mean word2: ")
# m3 = input("mean word3: ")
# m4 = input("mean word4: ")
meaning = input("mean word: ").split(',')
d[x] =meaning
# d[x] = [m, m2, m3, m4]
#? --------------------------------------------------------
x = input("Word: ")
meaning2 = input("mean word: ").split(',')
d[x] =meaning2
print(x)
#?-----------------2-----------------------------
wor = input("your word: ")
print("meaning: ", d.get(wor))