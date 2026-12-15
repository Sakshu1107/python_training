from pydantic import BaseModel

class Address(BaseModel):
    city:str
    zip_code:str

class Customer(BaseModel):
    name:str
    address:Address

data = {
    "name": "Charlie",
    "address": {
        "city": "Mumbai",
        "zip_code": "400001"
    }
}

customer = Customer(**data)

print(customer.address.city)  # Output: Mumbai



from pydantic import BaseModel, EmailStr, Field

class Student_registration(BaseModel):
   Name: str = Field(min_length=3,max_length=30)
   Age:int= Field(gt=18,description="This content is very Harmful")
   email:EmailStr

permit=Student_registration(Name="aryan",Age=69,email="aryan@gmail.com")

print(permit)
print(permit.model_dump())


# create Student Registration Using Input from user



from pydantic import BaseModel, EmailStr, Field, ValidationError

class Student_registration(BaseModel):
    Name: str = Field(min_length=3, max_length=30)
    Age: int = Field(gt=18, description="This content is very Harmful")
    email: EmailStr

try:
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    email = input("Enter Student Email: ")

    permit = Student_registration(Name=name,Age=age,email=email)

    print(permit)
    print(permit.model_dump())

except ValidationError as e:
    print(e)
