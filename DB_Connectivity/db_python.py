import mysql.connector
from mysql.connector import Error


try:
    connection = mysql.connector.connect(
        host ="localhost",
        user = "root",
        password = "Sakshu@2005",
        database = "Employeedb"
          )


    if connection.is_connected():
        cursor = connection.cursor()
        insert_query ="INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Lavanya','Mane','patilsakshi@gmail.com','20000','f','2')"
        cursor.execute(insert_query)
        connection.commit()

except Error as e :
    print(f"Error Occured - {e}")
    
finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")