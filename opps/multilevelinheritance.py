# base class
class vehicle:
    def vehicle_info(self):
        print('inside vehicle class')

# child class
class car(vehicle):
    def car_info(self):
        print('inside car class')

# child class
class sportsCar(car):
    def sport_car_info(self):
        print('inside sportsCar class')

# create object of sport car
s_car = sportsCar()

# access vehicles and car info using sportsCar object
s_car.vehicle_info()