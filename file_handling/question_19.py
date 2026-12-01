# Complete your Employee Management System
# You've implemented adding, updating, deleting and searching employees.

# Let's make it more professional by introducing a menu-driven program:
# ===== Employee Management System =====

# 1. Add Employee
# 2. Display Employees
# 3. Search Employee
# 4. Update Salary
# 5. Delete Employee
# 6. Exit

# Enter your choice:

import json

while True:
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    def load_employee():
        with open("employees.json", "r") as file:
            return json.load(file)

    def add_employee(name, salary):
        employee = load_employee()

        employee.append({
            "name": name,
            "salary": salary,
        })

    def display_employees(employees):
        employees = load_employee()
        
        for employee in employees:
            print(employee)

    def exit(employees):
        employess = load_employee()

        if choice == 6:
            
            break
        print("program terminated")

load_employee()

