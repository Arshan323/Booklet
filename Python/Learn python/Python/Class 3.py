

class bird:
    name = "bird"
    def __init__(self):
        print("Beard is ready")

    def run(self,mode):
        return f"{self.name} run {mode}"


class Animal_sing:
    def sing(self,song):
        return f"{self.name} sing {song}"

class Animal_swim:
    def swig(self):
        return f"{self.name} seem fast"

class Animal_dance:
    def dance(self):
        return f"{self.name} is now dancing"

class Animal_fly:
    def fly(self):
        return  f"{self.name} fly"

class Parrot(bird,Animal_sing,Animal_dance):
    name = "parrot"

    def __init__(self, name, age):
        super().__init__()
        self.name = name
        self.age = age

class Penguin(bird,Animal_swim,Animal_sing):
    name = "Penguin"

class seagull(bird,Animal_swim,Animal_sing):
    name = "seagull"

parrot1 = Parrot("Blu",3)
# print(parrot1.run("fast"))
# print(parrot1.fly())