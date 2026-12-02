
class Employee:
    def __init__(self, emp_id, emp_name, dept, salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.dept = dept
        self.salary = salary

    def display_info(self):
        print("Emp_ID:", self.emp_id)
        print("Emp_Name:", self.emp_name)
        print("Department:", self.dept)
        print("Salary:", self.salary)
        print("-----------------------------")


# Employee Management System
class EmployeeManagementSystem:
    def __init__(self):
        self.EmployeesList = []

    # Add Employee
    def add_employee(self, emp_id, emp_name, dept, salary):
        e = Employee(emp_id, emp_name, dept, salary)
        self.EmployeesList.append(e)
        print("Employee added successfully!")

    # Find Employee
    def find_employee(self, emp_id):
        for e in self.EmployeesList:
            if e.emp_id == emp_id:
                return e
        return None

    # Delete Employee
    def delete_employee(self, emp_id):
        e = self.find_employee(emp_id)

        if e is not None:
            self.EmployeesList.remove(e)
            print("Employee deleted successfully!")
        else:
            print("Employee not found!")

    # Display All Employees
    def display_employees(self):
        if not self.EmployeesList:
            print("No employees found!")
            return

        print("\n===== ALL EMPLOYEES =====")

        for e in self.EmployeesList:
            e.display_info()


# Main Function
def main():

    system = EmployeeManagementSystem()

    while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        # Add Employee
        if choice == 1:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Employee Name: ")
            dept = input("Enter Department: ")
            salary = int(input("Enter Salary: "))

            system.add_employee(emp_id, name, dept, salary)

        # Find Employee
        elif choice == 2:
            emp_id = int(input("Enter Employee ID to find: "))

            e = system.find_employee(emp_id)

            if e is not None:
                e.display_info()
            else:
                print("Employee not found!")

        # Delete Employee
        elif choice == 3:
            emp_id = int(input("Enter Employee ID to delete: "))
            system.delete_employee(emp_id)

        # Display All Employees
        elif choice == 4:
            system.display_employees()

        # Exit
        elif choice == 5:
            print("Thank you! Program exited.")
            break

        else:
            print("Invalid choice! Please try again.")


# Call Main Function
if __name__ == "__main__":
    main()
