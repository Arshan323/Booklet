class Robot:
    def __init__(self):
        self.a=12
        self._a = 22
        self.__a = 33
    def getVersion(self):
        return self.__getNum()

    def setVersion(self,version):
        self.__a = version

    def __getNum(self):
        return self.__a
obj = Robot()
print(obj.a)
print(obj._a)
# print(obj.__a)
# print(obj.__getNum)
print(obj.getVersion())
obj.setVersion(50)






