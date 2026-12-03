import mysql.connector
from mysql.connector import Error


try:
    connection = mysql.connector.connect(
        host ="localhost",
        user = "root",
        password = "Sakshu@2005",
        database = " university_db"
          )
    if connection.is_connected():
     cursor = connection.cursor()
     # insert single record #
    # insert_query = "insert into Student(student_id,student_name,gender,city,dept_id,admission_year) Values ('116','Rita','female','mumbai','2',2025)"
    # cursor.execute(insert_query)
    # connection.commit()


    ## insert multiple records ##
    # insert_query = "insert into Department (dept_id ,dept_name, hod) Values(%s, %s, %s)"
    # values = [
    #   ("16", "Datascience", "Dr.Sakshi"),
    #   ("17", "IT", "Dr. Prachiti")
    # ]
    # cursor.executemany(insert_query, values)
    # connection.commit()

    ##update row ##
    # query = "Update Student Set Student_name ='Snehal' where city = 'Mumbai'"
    # cursor.execute(query)
    # connection.commit()

    ## delete Row ##
    # parent_query = "Delete from Enrollment where student_id = '102'"
    # cursor.execute(parent_query)
    # connection.commit()

    # delete_query = "Delete from Student where student_name = 'Priya'"
    # cursor.execute(delete_query)
    # connection.commit()

    ## fetch all ##
    # cursor.execute("Select * from Department")
    # myresult = cursor.fetchall()
    # for data in myresult:
    #   print(data)

      ## fetching one record
    # query= "SELECT * FROM Department WHERE hod='Dr.Sakshi'"
    # cursor.execute(query)
    # myresult = cursor.fetchall()
    # for data in myresult:
    #    print(data)

    ## Using Order by ##   
    # query= "SELECT * FROM Student ORDER BY student_name"
    # cursor.execute(query)
    # myresult = cursor.fetchall()
    # for data in myresult:
    #    print(data)

     ## Joins ##
    query = "SELECT Student.student_name, city, Department.dept_name From Student INNER JOIN Department ON Student.dept_id = Department.dept_id"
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
    print("connection closed")