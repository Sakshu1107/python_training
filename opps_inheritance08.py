# import math
# class Shape: # parent class
#     def cal_area():
#         pass
#     def cal_peri():
#         pass

# class Circle(Shape): # child class
#    def __init__(self,r):
#        self.r = r

#    def cal_area(self):
#        return math.pi *self.r * self.r 

#    def cal_peri(self):
#        return 2 * math.pi * self.r
# r = 4
# c1 = Circle(r)
# c_peri = round(c1.cal_peri(),2)
# c_area =c1.cal_area()
# print("Area of Circle is =",c_area)
# print("Perimeter of Circle is =",c_peri)


# # using class inheritance to create a Dog class that inherits from an Animal class

# class Animal: # parent class
#     def getName():
#        pass
#     def noOfLegs():
#        pass

# class Dog(Animal): # child class
#     def __init__(self,name,legs):
#         self.name = name
#         self.legs = legs    

#     def getName(self):
#         return self.name

#     def noOFlegs(self):
#         return self.legs

# name = "Bruno"
# Legs = 4
# d1 = Dog(name,Legs)
# print("Name of Dog is = ",d1.getName())
# print("Number of Legs of Dog is =",d1.noOFlegs())

#use of super keyword
class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        #calling the superclass method using super() function
        c_name = super().get_company_name()
        print("john works at",c_name)

#creating object of child class
emp =Employee()
# emp.info()
emp.get_company_name()