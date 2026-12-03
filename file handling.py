import csv 

with open(r"C:\Users\saksh\Downloads\departments.csv", newline="") as csvfile:
    data = csv.reader(csvfile,delimiter = ',')
    for row in data :
        print(' '.join(row))