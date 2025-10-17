# l = ['a', 'b', 'c','d']
# for i in range(0,len(l)):
#     print(i,":", l[i])
# ? --------------------
# print(enumerate(['a', 'b', 'c','d']))
# print(list(enumerate(['a', 'b', 'c','d'])))
# ? --------------------
# l = ['a', 'b', 'c','d']
# for i,j in enumerate(l,1):
#     print(i,":", j)
#! zip
# x = ['a', 'b', 'c', 'd']
# y = [4, 23, 43, 40]
# for i in range(0, len(x)):
    # print("name:", x[i], "age:", y[i])
# ? -----------------------------------------
# x = ['a', 'f', 'c', 'g']
# y = [20, 18, 25, 36]
# for i, j in zip(x, y):
#     print("name:", i, "age:", j)
#! reversed
# x = ['a', 'f', 'c', 'g']
# y = [20, 18, 25, 36]
# for i in reversed(x):
    # print(i)
#! sorted
x = ['a', 'f', 'c', 'g']
y = [20, 18, 25, 36]
for i in reversed(sorted(x)): #? ,reverse =True 
    print(i)
