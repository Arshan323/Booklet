class Car:
    color = 'red'
    def __init__(self,color = 'black',model = 2021):
        self.color = color
        self.model = model

    @classmethod
    def sayhello(self):
       return  self.color

    @classmethod
    def setcolor(self,color):
        self.color = color
        print(self.color)

    @staticmethod
    def saygoodbye(name):
        print(name)

    @property
    def say_Hello(self):
        return "hi"

    def setcolor(self,color):
        self.color = color
        print(self.color)
        return f"{color}\nThis is color"
#--------------------------------------------
# car1 = Myclass('red','2011')
# car2 = Myclass('blue','2024')
#
# print(car1.color)
# print(car1.sayhello())
#-------------------------------------------
print(Car.sayhello())
Car.saygoodbye("arshan")
car = Car()
print(car.say_Hello)
