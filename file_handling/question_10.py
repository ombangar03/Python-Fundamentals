import csv 

employee = [
    ["Rahul", 25, 30000],
    ["Amit", 28, 40000],
    ["Priya", 24, 35000]
]

with open("employee.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "age", "salary"])   # write one row
    writer.writerows(employee)                    # write multiple rows