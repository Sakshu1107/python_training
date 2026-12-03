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

        # Adding one record #
        insert_query ="INSERT INTO Employees(FirstName, LastName, Email, Salary, Gender, DepartmentID)VALUES('Lavanya','Mane','patilsakshi@gmail.com','20000','f','2')"
        cursor.execute(insert_query)
        connection.commit()
      
       # Adding new row in dept table using values #####
        insert_query = "Insert Into departments (DepartmentID ,DepartmentName,Location) Values(%s, %s, %s)"
        Values = ("7","comp","Delhi")
        cursor.execute(insert_query,Values)
        connection.commit()

        ## Adding multiple rows ##  
        insert_query = "Insert into departments (DepartmentID,DepartmentName, Location) Values(%s, %s, %s)" 
        Values = [
            ("8", "SocialMedia", "Mumbai"),
            ("9", "PR", "Pune"),
            ("10", "NGO", "Bangalore"),
             ("11", "Data science", "Bangalore")
        ]
        cursor.executemany(insert_query, Values)
        connection.commit()

        ## Update Row ##
        query = "Update employees Set LastName = 'Sharma' where FirstName = 'Lavanya'"
        cursor.execute(query)
        connection.commit()

        ## delete row ##
        parent_query = "Delete from Employee_Project where employeeID = '1'"    
        cursor.execute(parent_query)
        connection.commit()

        query = " Delete from employees where FirstName = 'Rahul'"
        cursor.execute(query)
        connection.commit()

        ## fetch all ##
        cursor.execute("Select * from departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


        # # Fetching one record ##
        query= "SELECT * FROM departments WHERE Location='Chennai'"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


        ## Using Order by ##   
        query= "SELECT * FROM employees ORDER BY FirstName"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

         ## Joins ## 
        query = "SELECT employees.FirstName, employees.LastName, departments.DepartmentName FROM employees INNER JOIN departments ON employees.DepartmentID = departments.DepartmentID"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)  
      

except Error as e :
    print(f"Error Occured - {e}")
    
finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")