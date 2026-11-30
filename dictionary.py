#student Dictionary
student_dict = {
    "roll_no" : 12,
    "name" : "ram",
    "std" : 9,
    "marks" :90,
    "marks": 100 # it will not give error but it will replace the previous value of marks key with new value 100 
    }

student_dict["marks"] = 100

print(student_dict)

print("\n")

# for accesssing values using keys
roll = student_dict["roll_no"]
print("Roll no =", roll)

print("\n")


# using get() method to access the values
roll_get = student_dict.get("roll_no")
print("by using get function roll no =",roll_get)


print("\n")


# adding new key value pair in dictionary
student_dict["school"] = "Saraswati"
print(student_dict)

print("\n")

# getting all keys
allkeys= student_dict.keys()
print(allkeys)

print("\n")

# getting all values
allvalues = student_dict.values()
print(allvalues)

print("\n")

for student_key in student_dict.keys():
    print(student_key)

    print("\n")

for student_values in student_dict.values():
    print(student_values)


#Employee Dictionary
employee_dict = {
    "emp_id" : 101,
    "emp_name" : "neha",
    "emp_dept" : "IT",
    "emp_salary" : "50000",
    "emp_exp" : "2 years"
}

print(employee_dict)

print("\n")

# add new key value pair emp joined in 2025
employee_dict["emp_joined"] = 2025
print(employee_dict)

print("\n")

#print all keys one by one
for employee_key in employee_dict.keys():
 print(employee_key)



print("\n")

#print all values one by one 

for employee_values in employee_dict.values():
 print(employee_values)

 print("\n")

emp_dept = employee_dict["emp_dept"]
print("Department =", emp_dept)


# #create dictionary of countries and capitals

country_dict ={
    "India" : "Delhi",
    "France" : "Tokyo",
    "Japan" : "Japan",
    "Australia": "Paris"
}
print(country_dict)
allkeys= country_dict.keys()
print(allkeys)

allvalues=(country_dict)
allvalues=country_dict.values()
print(allvalues)


India = country_dict["India"]
print("capital =", India)

France =country_dict.get("France")
print("by using get function country captal is:=",France)

Australia = country_dict["Australia"]
print("Australia Capital is: =",Australia)



student_dict = {
    "name" : "Sakshi",
    "marks": "23",
    "std": 2,
    "roll no" : 10

}

print(student_dict)

name =student_dict.get("name")
print("by using get student name is:=",name)

marks =student_dict.get("marks")
print("the student marks is:",marks)



# 1. create a student dictionary to store a student's details: Name: Rahul Age: 20 Branch: Computer Engineering
		
Student_dict = {
    "Name" : "Rahul",
    "Age" : "20",
    "Branch" : "Computer Engineering"
}
# Display the Complete Dictionary
print(Student_dict)

 #write a program to display the students age using the key age
Age =Student_dict.get("Age")
print("Rahul's age is:=",Age)

Age = Student_dict["Age"]
print("Age is  =", Age)

#2. Create a dictionary named products with the following data:'Laptop': 50000,'Mouse': 500,'Keyboard': 1000
Productprice_dict = {
    "Laptop" : "50000",
    "Mouse" : "500",
    "Keyboard" : "1000"
    }
 #i) display the price of Mouse.

Mouse = Productprice_dict["Mouse"]
print("Mouse Price is =", Mouse)

#ii) update price of keyboard to 1200
		
Productprice_dict["Keyboard"] = 1200
print(Productprice_dict)



employee_list = ["sweety","amit","sakshi","neha"]
print(employee_list)
print("before adding john:")
print(employee_list)

print("after adding john:")
employee_list.append("john")
print("employee_list")

print("after removing amit:")
employee_list.remove("amit")
print("employee_list")

print("after deleting index 1:")
del employee_list[1]
print("employee_list")

for employee in employee_list:
    print(employee)

student_list = ["neha","amit","john","seema"]
print(student_list)
print(student_list[2])
student_list[2] = "janvi"
print(student_list[2])

for student in student_list:
    print(student)




