# oops
#class
class person:
    dept = "comp"
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def getage(self):
        return self.age

p1 = person("pratham",20)
p_name = p1.name
print("name = ",p_name)

p_age = p1.getage() #get age using function
print("age",p_age)

depart = p1.dept
print("department =",depart)

class circle:
    def __init__(self,radius,pi=3.14):
        self.radius = radius
        self.pi = pi
    def calculate_area(self):
        return self.pi*self.radius*self.radius

radius = int(input("enter radius:"))
c= circle(radius)
print("area of circle =",c.calculate_area())

