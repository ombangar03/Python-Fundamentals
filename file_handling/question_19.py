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

def load_employee():
    try:
        with open("employees.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Employee file not found. Creating a new file.")

        employees = []

        with open("employees.json", "w") as file:
            json.dump(employees, file, indent=4)
        
        return employees

def save_employee(employees):
    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)

def add_employee(name, salary):
    employees = load_employee()

    employees.append({
        "name": name,
        "salary": salary,
    })
    save_employee(employees)
    print("Employee added successfully.")

def get_salary():
    while True:
        try:
            salary = int(input("Enter employee salary: "))

            if salary <= 0:
                print("salary must be greater than zero.")
                continue
            
            return salary

        except ValueError:
            print("Invalid salary. Please enter a number.")
            


def display_employees():
    employees = load_employee()
    
    for employee in employees:
        print(employee)

def search_employee(name):
    with open("employees.json") as file:
        emp_name = json.load(file)
        # print(emp_name)
        for emp in emp_name:
            if emp["name"].lower() == name.lower():
                print(emp)
                break
        else:
            print("Employee not found")

def update_salary(name, new_salary):
    employees = load_employee()

    found = False
    for em in employees:
        if em["name"].lower() == name.lower():
            em["salary"] = new_salary
            found = True
            break

    if found:
        save_employee(employees)
        print("Salary Updated Successfully")
    else:
        print("Name not found in file.")

def delete_employee(name):
    employees = load_employee()

    found = False
    for emp in employees:
        if emp["name"].lower() == name.lower():
            # employees.remove(emp)
            found = True
            break
    
    if found:
        employees.remove(emp)
        print("Employee removed successfully")  
        save_employee(employees)
        print("file saved successfully")

    else:
        print("Employee not found")     
        
while True:
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search employee")
    print("4. Update Salary")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        #ask for employee name
        name = input("Enter the employee name: ")

        salary = get_salary()

        if salary is not None:
            add_employee(name, salary)

    elif choice == "2":
        display_employees()

    elif choice == "3":
        name = input("Enter the name to search: ")
        search_employee(name)
        # print("Program Terminated")
        # break
    
    elif choice == "4":
        name = input("Enter the name of an Employee: ")
        new_salary = get_salary()

        if new_salary is not None:
            update_salary(name, new_salary)

    elif choice == "5":
        name = input("Enter the name of the employee: ")
        delete_employee(name)    
    
    elif choice == "6":
        break

    else:
        print("invalid choice")