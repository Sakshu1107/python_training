#parent class
class Person:
    def person_info(self, name, age):
        print("Inside Person Class")
        print("Name:", name, "Age:", age)

 #Parent class 2
class Company:
    def company_info(self, company_name, location):
        print("Inside Company class")
        print("Company Name:", company_name, "location:", location)


#child class'
class Employee(Person, Company):
    def Employee_info(self, salary, skill):
        print("Inside Employee class")
        print("salary:", salary, "Skill:", skill)

 # creating objevt of employee class'
emp = Employee()
emp.person_info("John",30)
emp.company_info("ABC Corp", "New York")
emp.Employee_info("50000", "Python")       
