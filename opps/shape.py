# single inheritence
import math

class shape:
    def calc_area():
        pass
    def cal_peri():
        pass

class circle(shape): #child class
    def __init__(self,r):
        self.r = r
    def calc_area(self):
        return math.pi*r*r

    def cal_peri(self):
        return 2*math.pi*r

r = 10
c1= circle(r)
c_area = c1.calc_area()
c_peri = round(c1.cal_peri(),2)
print("area of circle = ",c_area)
print(" perimeter = ",c_peri)

