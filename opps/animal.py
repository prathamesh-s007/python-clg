class animal:
    def species():
        pass

class dog(animal):
    def __init__(self,name):
        self.name = name

    def species(self):
        return dog

name = input("enter dog name:")
d = dog(name)
print("name of dog:",d.name)