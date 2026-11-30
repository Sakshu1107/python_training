
# using try and Exception 
try:
    num = int(input("Enter any number:"))
    100 / num
    print("Result =", result)

except ZeroDivisionError:
    print("Don't enter 0, it will give an error.")

except ValueError:
    print("Please enter numeric value.")

except NameError:
    print("Variable is not declared.")
finally:
    print("This is finally Block, it will execute no, matter")    
 