# Next: A small real-world challenge
# Let's build a simple employee management JSON program.

# Your task:
# 1. Create a list containing three employee dictionaries.
# 2. Store the list in employees.json.
# 3. Read the file.
# 4. Loop through the employees and print only employees whose salary is greater than ₹30,000.
# This combines:
# - Lists
# - Dictionaries
# - Loops
# - Conditions
# - JSON file handling
import json

employees = [
    {"name": "Rahul", "salary": 40000},
    {"name": "Ravi", "salary": 30000},
    {"name": "Ram", "salary": 45000},
]

with open("employees.json", "w") as file:
    json.dump(employees, file)
    print("store successfully")

with open("employees.json", "r") as file:
    data = json.load(file)
    print(data)
    print(type(data))
    print("file read successfully")
    for emp in data:
        if emp["salary"] > 30000:
            print(emp)

with open("employees.json", "r") as file:
    data = json.load(file)
    # print(data)
    for emp in data:
        if emp["salary"] == 40000:
            emp["salary"] = 50000
            print(emp)
        
        
# print(data)

with open("employees.json", "w") as file:
    json.dump(data, file)
    # print(data)
    print("updated successfully")

with open("employees.json", "r") as file:
    data = json.load(file)
    print(data)
    





