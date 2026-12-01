class Vehicle:
    def Vehicle_info(self):
        print("Inside Vehicle Class")


class Car(Vehicle):
    def Car_info(self):
        print("Inside Car class")

class Truck(Vehicle):
    def Truck_info(self):
        print("Inside Truck class")


 #Sports Car  cam inherit properties of vehicle and car
class Sportscar(Car,Vehicle):
    def Sportscar_info(self):
        print("Inside Sports Car class")
# creating ooject
s_car = Sportscar()

# calling methods
s_car.Vehicle_info()
s_car.Car_info()
s_car.Sportscar_info()
       