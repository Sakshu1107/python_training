#1. Create a class named as Dog Send its name and breed as parameters to object and print . Create 5 objects of dog class and print values .

class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

    def GetDogInfo(self):
        print(f'The Dogs name is {self.name} and it is of breed {self.breed}')


dog_1 = Dog("Bruno","Pomeranian")
dog_1.GetDogInfo()

dog_2 = Dog("Rocky","Bulldog")
dog_2.GetDogInfo()

dog_3 = Dog("Charlie","Husky")
dog_3.GetDogInfo()

dog_4 = Dog("Tommy","Rottweiler")
dog_4.GetDogInfo()

dog_5 = Dog("Buddy","Doberman")
dog_5.GetDogInfo()


#2. Create a class Car . Initialize its attributes - name, brand, color, year   Print all details and if year is less than 2000 print “ {car name } should go in scrap .

class Car:
    def __init__(self,name,brand,color,year):
        self.name=name
        self.brand = brand
        self.color  = color
        self.year = year

    def GetInfo(self):

        print(f'Your name is {self.name} and your car is of brand {self.brand} and its year is {self.year} it is of color {self.color}' )

        if self.year <=2000:
            print("Your Car is nor more under maintainable condition. It needs to go to the ScrapYard")
        else:
            print("Your car is in perfect quality ccondition")


car_1 = Car("Rahul","BMW","White",1998)
car_1.GetInfo()

car_2 = Car("Priya","Audi","Red",2015)
car_2.GetInfo()