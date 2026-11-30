def deco_example(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper

# syntax isn like greet = decorator(greet), decorator calls other 
# functions wrapper(user defined) and call greet

@deco_example
def greet():
    print("hello world")

greet()   

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
   return "Hello World"
@changecase
def otherfunct():
    return "bye bye"

print(myfunction())
print(otherfunct())

