

# print the no only divisible 5 
number_list =[34,45,90,55,80,12]
lst_5 =[]
for num in number_list:
    if num % 5 == 0:
        lst_5.append(num)
        
        
print(lst_5)



#to check the largest no

num_list = [12, 23, 45, 56, 67]

largest = num_list[0]

for num in num_list:
    if num > largest:
        largest = num

print(largest, "is largest")

# to check the smallest no
num_list = [12, 23, 45, 56, 67]

smallest = num_list[0]

for num in num_list:
    if num < smallest:
        smallest = num

print(smallest, "is smallest")

#to check even and odd
list = [12.10,5,7,6,9,2]
evencount = 0
oddcount = 0

for num in list:
     if num % 2 == 0:
          evencount+=1
        
     else:
          oddcount+=1

print("even",evencount)
print("odd",oddcount)


