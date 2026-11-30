#simple person class
class person:
  dept = "comp"
  def __init__(self,name,age):
       self.name = name
       self.age = age

  def getAge(self):
       return self.age

p1 = person("Prachiti",20)
p_name = p1.name

print("name = ",p_name)


p1_age = p1.getAge()
print("age =" ,p1_age)
p1_dept = p1.dept
print("Dept =",p1_dept)


# class circle  and calculate area and perimeter of circle
import math
class Circle:

    def __init__(self,radius):
        self.radius = radius
    def Calculate_area(self):
        area = math.pi*(self.radius)*(self.radius)    
        return area
    def Calculate_perimeter(self):
        perimeter = 2*math.pi*(self.radius)
        return perimeter
radius = int(input("enter the radius:"))
c1 = Circle(radius)
print("radius=",c1.radius)
print("area=",round(c1.Calculate_area(),2))
print("the perimeter of circle is=",round(c1.Calculate_perimeter(),2))

#create a class  - course_info 

class Course_info:
    college_name = "Saraswati"    
    def showInfo(self,course_name,duration):
        print(f"my course is {course_name} of duration {duration} at {self.college_name}")

course = Course_info()
course.showInfo("comp","3")