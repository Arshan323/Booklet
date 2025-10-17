class Point:
    def __init__(self,a,b):
        self.x = a
        self.y = b

    def __str__(self):
        return f"point x : {self.x} , point y: {self.y}"

    def __add__(self,other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x,y)

    def __sub__(self,other):
        x = self.x - other.x
        y = self.y - other.y
        return Point(x,y)

    def xx(self):
        return 'xx'

p1 = Point(1, 5)
p2 = Point(2 , 8)
print(p1-p2)


print(p1)
print(p1+p2)

p3 = p1-p2

print(p3.xx())

