# Next practice: csv.DictWriter()

import csv

employees = [
    {"name": "Rahul", "age": 25, "salary": 30000},
    {"name": "Amit", "age": 28, "salary": 40000},
]

# employees = [
#     {"name": "Rahul", "age": 25},
#     {"name": "Amit", "age": 28}
# ]

# for employee in employees:
#     print(type(employee))
#     quit()

with open("employees.csv", "w", newline="") as file:
    fieldnames = ["name", "age", "salary"]

    writer = csv.DictWriter(file,fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(employees)