# function to calculte addition,subtraction, multipliction,division of two numbers.
num1 = 10
num2 = 20

def addition(num1,num2):
    sum = num1+num2
    print("sum",sum)


def subtraction(num1,num2):
    sub = num1-num2
    print("subtraction",sub)


def multiply(num1,num2):
    mul = num1*num2
    print("multiply",mul)


def division(num1,num2):
    div = num1/num2
    print("division",div)

addition(num1,num2)
subtraction(num1,num2)
multiply(num1,num2)
division(num1,num2)  

#function to calculate Area of Circle 
radius = 3
def circle(radius,pi=3.14):
    area = 3.14 * (radius*radius)
    print("the area of circle is",area)

circle(radius)  

#Function to calculate Simple Interest
p = 10000
t = 3

def Simple_Interest(p,t,r=4):
    SI = p*r*t/100
    print("The simple Interest is:",SI)
Simple_Interest(p,t)  

#3.Write a function calculate_grade() that accepts marks and returns:

marks = int(input("enter your marks:"))

def Calculate_grade(marks):
    if marks >=90: 
        return "A"
    elif marks >=75:
        return "B"
    elif marks >=50:
         return "C"

    else :
         return "F"


grade = Calculate_grade(marks)

print("Your Grade is:", grade)

 #Write a function reverse_number() that accepts an integer and returns the reversed number.
num = int(input("Enter a number:"))

def reverse_number(num):
    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10

    return rev
result = reverse_number(num)
print("Reverse number is:",result)    


