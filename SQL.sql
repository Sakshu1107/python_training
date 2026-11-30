Create Database university_db;
Use university_db;
Create Table Department(
dept_id  INT Primary key,
dept_name Varchar(50) UNIQUE NOT NULL,
hod Varchar(50)
);

Create Table Student (
student_id Int Primary key,
student_name Varchar(50) NOT NULL,
gender ENUM('MALE', 'FEMALE'),
city Varchar(50),
dept_id INT,
admission_year int,
FOREIGN KEY(dept_id)
References Department(dept_id)
);

Create  table Courses (
course_id Int Primary Key,
course_name Varchar(50),
credits Int Check(credits BETWEEN 2 and 6)
);

Create Table Enrollment (
enroll_id INT Primary Key,
student_id INT,
course_id INT,
marks Int Check(marks BETWEEN 0 and 100),
foreign key(student_id)
references Student(student_id),
foreign key(course_id)
references Courses(course_id)
);

INSERT INTO Department VALUES
(1, 'Computer Engineering', 'Dr Sharma'),
(2, 'Information Technology', 'Dr Patil'),
(3, 'Electronics', 'Dr Gupta'),
(4, 'Mechanical', 'Dr Singh'),
(5, 'Civil Engineering', 'Dr Deshmukh'),
(6, 'Electrical Engineering', 'Dr Kulkarni'),
(7, 'Artificial Intelligence', 'Dr Joshi'),
(8, 'Data Science', 'Dr Mehta'),
(9, 'Chemical Engineering', 'Dr Verma'),
(10, 'Automobile Engineering', 'Dr Shah'),
(11, 'Information Systems', 'Dr More'),
(12, 'Biotechnology', 'Dr Pawar'),
(13, 'Computer Science', 'Dr Patil'),
(14, 'Instrumentation', 'Dr Kulkarni'),
(15, 'Mathematics', 'Dr Desai');

INSERT INTO Student VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Thane',4,2023),
(106,'Neha','Female','Navi Mumbai',5,2022),
(107,'Karan','Male','Mumbai',6,2021),
(108,'Pooja','Female','Pune',7,2023),
(109,'Arjun','Male','Nagpur',8,2022),
(110,'Anjali','Female','Nashik',9,2021),
(111,'Sakshi','Female','Navi Mumbai',11,2023),
(112,'Vikas','Male','Mumbai',12,2022),
(113,'Riya','Female','Pune',13,2023),
(114,'Akash','Male','Thane',14,2021),
(115,'Pallavi','Female','Nashik',15,2022);


INSERT INTO Enrollment VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,92),
(8,108,8,87),
(9,109,9,89),
(10,110,10,95),
(11,111,11,88),
(12,112,12,79),
(13,113,13,91),
(14,114,14,84),
(15,115,15,93);

Select * from Department;
Select * from Student;
Select * from Courses;
Select * from Enrollment;

insert into Student values
(116,'Sakshi','Female','Mumbai',1,2023);

-- read operation--
Select * from Student Where student_name = 'Neha';

Select * from Student Where student_name = 'Rahul';

select * from Student where admission_year = 2021;

Select * from Student where city = "Mumbai";

Select * from Student where student_name LIKE 'A%' ;

Select * from Student where student_name LIKE '%A%' ;

Select * from Student where student_name LIKE 'K%' ;

Select student_name from Student where gender = "Female";

Select Count(*) from Student where gender = "Female";

Select * from Student Where gender = "female" And city = "Mumbai";




/* Update Operation */
Update Student Set city = "Mumbai" Where student_id = 106;

Update Student set admission_year = 2021 where student_id = 103;


# Delete
Delete From Student 
Where student_id = 116;

-- order by --
Select * from Student order by student_name;
/* Arrange the data in descending order ny student name*/
Select * from Student order by student_name desc;
/* Arrange the data in ascending order by student name  */
Select * from Student order by student_name asc;

Select * from Enrollment order by marks;
/* arrange the marks in descending order*/
Select * from Enrollment order by marks desc;

/* find highest marks from table */
Select Max(marks) from enrollment;
/* find th*/
Select Min(marks) from enrollment;

Select Sum(marks) from Enrollment;

# Group by 
select dept_id,
count(*) As total_Students
From student
group by dept_id;

Select student_id, dept_id from Student;

select course_id,
count(*) As total_Students
From Enrollment
group by course_id; 

# avg marks of course grouped by course_id
select course_id,
Avg(marks)
From Enrollment
group by course_id;


# tota; student as per city
select city , 
count(*) as Total_Students
From Student 
group by city; 

# Having - which dept has more than 1 student
Select dept_id , 
count(*)  
from Student 
group by dept_id
 Having Count(*)>1;
 
 # who has marks greater than 80 group by course_id
 Select course_id,
 Count(*)
 from Enrollment
 group by course_id
 Having count(*) >80;
 
 #course which has avg marks greater than 80
  Select course_id,
 Avg(marks)
 from Enrollment
 group by course_id
 Having AVG(marks) >80;
 
 Select * from Enrollment where student_id = 104;
 
 select * from Student Where student_id = 104;
 
 delete from Student where student_id = 104;
 
 delete from Enrollment where student_id = 104;
 
 # subqueries =
 select * 
 from Enrollment 
 where marks = 
 (
 select MAX(marks)
 from Enrollment
 );
 















