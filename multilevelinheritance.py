
#Base class
class Vehicle:
    def Vehicle_info(self):
        print("This is a vehicle class")

class Car(Vehicle):
    def Car_info(self):
            print("This is a Car")


class ElectricCar(Car):
 def ElectricCar_info(self):
     print("This is an Electric Car")


e1 = ElectricCar()

e1.Vehicle_info()
e1.Car_info()
e1.ElectricCar_info()


#Base class
class Father:
    def Father_info(self):
        print("Father's name is John")

class Mother(Father):
    def Mother_info(self):
        print("Mother's name is Kalpana")

class Son(Mother):
    def Son_info(self):
        print("Son's name is Sarthak")

g1 = Son()
g1.Father_info()
g1.Mother_info()

g1.Son_info()       

