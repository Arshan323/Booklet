

class Myclass:
    color = "red"

    def setcolor(self,color):
        self.color = color
        return f"{color}\nThis is color"

myobject = Myclass()
myobject2 = Myclass()

myobject2.color = "green"
print(myobject.color)
print(myobject2.color)
print(myobject2.setcolor("yellow"))








