# to print Hello world 
print("Hello World");


# python code to check greatest number 
a = 10;
b = 20;
print("The greatest Number:",max(a,b));


# Python code to check the person is eligible to vote or not
age = int(input("Enter Your age:"));
if(age >= 18):
    print("You are eligible to vote");
else:
    print("You are not eligible to vote");



age = int(input("Enter Your age:"));
criteria_age = 18;
if(age >= criteria_age):
    print("You are eligible to vote");
else:
    print("You are not eligible to vote");


# Balance cheking 
min_balance = 2000;
curr_balance = 8000;
withdraw_amt = int(input("Enter the amount you want to withdraw:"));
if(withdraw_amt > min_balance):
    print("Insufficient Balance");
elif(curr_balance - withdraw_amt < min_balance):
    print("insufficient balance You need to Maintain minimum balance of 5000");
elif(withdraw_amt <= 0):
    print("Please enter a valid withdrawal amount");
else:
    curr_balance = curr_balance - withdraw_amt;
    print("Your current balance is:",curr_balance);



# Simple Calculator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Addition is:", a+b)

elif choice == 2:
    print("Subtraction is:", a-b)

elif choice == 3:
    print("Multiplication is:", a*b)

elif choice == 4:
    print("Division is:", a/b)


else:
    print("Invalid Choice")





balance = 8000

print("1. Withdraw")
print("2. Deposit")
print("3. Show Balance")
print("4. Exit")
choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter amount to withdraw: "))

    if amount <= balance:
        balance = balance - amount
        print("Withdraw successful")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance")

elif choice == 2:
    amount = int(input("Enter amount to deposit: "))
    balance = balance + amount
    print("Deposit successful")
    print("Updated balance:", balance)

elif choice == 3:
    print("Your balance is:", balance)

elif choice == 4:
    print("Thank you!")

else:
    print("Invalid choice")



# to check leap year
year = int(input("Enter a year:"))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")



for x in range(5):
   print("Hello World")
   print(x) # it 
#will start from 0 to 4

# to print sum of no
num = 0

for x in range(10,21):
    sum = sum + x
print(x)
print("sum=",sum)
# printing evem no
for x in range(10,21,2):
    print(x) # it will print even numbers from 10 to 20

#printing odd no
for x in range(11,21,2):
          print(x) # it will print odd numbers from 11 to 19

text ="Hello World"
vowels= "aeiou"
count=0
vowellist = []


for char in text.lower():
    if char in vowels:
     if char not in vowellist:
      vowellist.append(char)
    count=count+1
print("list of vowels:" ,vowellist)
print("no. of vowels:" ,count)

#to print the greatest no
a=10
b=50
c=40
# print("the greatest no:",max(a,b,c))

if(a>b & a>c):
    print("greater no:",a)
elif(b>a & b>c):
    print("greater no:",b)

else:
    print("greater no:",c)

 #conversion of farenheit to celcius

farenheit = float(input("Enter Temperature in farenheit:"))
celsius = (farenheit - 32) * 5/9

print("Temperature in celsius:", celsius)


text ="Hello World"
vowels= "aeiou"
count=0
vowellist = []

# to print no of vowels and list 
for char in text.lower():
    if char in vowels:
     if char not in vowellist:
      vowellist.append(char)
    count=count+1
print("list of vowels:" ,vowellist)
print("no. of vowels:" ,count)

 #to check leap year
year = int(input("Enter a year:"))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")


#to print pattern
for row in range(1,6):
    for num in range(row):
        print(num,end=" ")
    print("\n")


for row in range(1,6):
    for num in range(row):
        print(num+1,end=" ")
    print("\n")


for row in range(1,6):
    for num in range(row):
        print(row,end=" ")
    print("\n")



# to reverse the no
num = int(input("Enter the number you want to reverse: "))
rev = 0 
temp = num 
while num > 0 : 
    digit = num % 10
    rev = rev*10  + digit
    num = num // 10

print("The reversed number is:", rev)

if temp == rev:
    print(f'{temp} is a palindrome number')

sum=0
for i in range(1,11):
    sum+=i
print("sum:",sum)


num = int(input("Enter a number"))
sum = 0
for i in range(1,num+1):
        sum += i
print("sum:",sum)   



