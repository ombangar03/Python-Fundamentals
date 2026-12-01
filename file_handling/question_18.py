# Create a program with these operations:
# 1. Add a new employee.
# 2. Display all employees.
# 3. Search for an employee by name.
# 4. Update an employee's salary.
# 5. Delete an employee by name.

import json

employees = [
    {"name": "Rahul", "salary": 40000},
    {"name": "Ravi", "salary": 30000},
    {"name": "Ram", "salary": 45000},
]





# with open("employees.json", "w") as file:
#     json.dump(employees, file)
#     print("store successfully")

# with open("employees.json", "r") as file:
#     data = json.load(file)
#     print(data)
#     print(type(data))
#     print("file read successfully")
#     for emp in data:
#         if emp["salary"] > 30000:
#             print(emp)

# with open("employees.json", "r") as file:
#     data = json.load(file)
#     # print(data)
#     for emp in data:
#         if emp["salary"] == 40000:
#             emp["salary"] = 50000
#             print(emp)
        
        
# # print(data)

# with open("employees.json", "w") as file:
#     json.dump(data, file)
#     # print(data)
#     print("updated successfully")

# with open("employees.json", "r") as file:
#     data = json.load(file)
#     print(data)

# --------------------------------------------------------------------------

# with open("employees.json", "r") as file:
#     # employees.append({"name":"Om", "salary": 55000})
#     json.load(file)

# print(employees)

# employees.append({"name":"Om", "salary": 55000})

# with open("employees.json", "w") as file:
#     json.dump(employees, file, indent=4)

# print(employees)
# print("added successfully")



# with open("employees.json", "r") as file:
#     emp = json.load(file)
#     print(emp)
#     for employee in emp:
#         if employee["salary"] == 30000:
#             employee["salary"] = 39000
#             print(employee)
# # One improvement: search by employee name rather than salary, 
# # because multiple employees could have the same salary.


# with open("employees.json", "w") as file:
#     json.dump(emp, file)
# print(emp)
# print("salary update successfully")


# with open("employees.json", "r") as file:
#     e = json.load(file)
#     print(e)
#     name_to_delete = "Ram"
#     for em in e:
#         if em["name"] == name_to_delete:
#             e.remove(em)
#             break
#     print(e)
#     print("successfully deleted")


# with open("employees.json", "w") as file:
#     json.dump(e, file, indent=4)

# print("deleted confirmed")


import json

def load_employees():
    with open("employees.json", "r") as file:
        return json.load(file)


def save_employees(employees):
    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)


def add_employee(name, salary):
    employees = load_employees()

    employees.append({
        "name": name,
        "salary": salary
    })

    save_employees(employees)
    print("Employee added successfully")


def display_employees():
    employees = load_employees()

    for employee in employees:
        print(employee)

# Create a search_employee(name) function that:
# 1. Reads employees from employees.json.
# 2. Searches for an employee using their name.
# 3. If found, prints their complete details.
# 4. If not found, prints "Employee not found".
# Example:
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


search_employee("Rahul")
# display_employees()




