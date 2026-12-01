# Next practical exercise
# Let's combine what we've learned.

# Create a Python dictionary representing an employee with:
# - name
# - age
# - department
# - skills (a list of at least two skills)

# Then:
# 1. Write the dictionary into employee.json using json.dump().
# 2. Read it back using json.load().
# 3. Print the employee's name and skills.
# 4. Print the type of the loaded data.
import json

employee = {
    "name": "Ravi",
    "age": 27,
    "department": "Computer Science",
    "skills": ["Python", "SQL", "FastAPI"],
}

with open("employee.json", "w") as file:
    json.dump(employee, file)
    print("file saved successfully")

with open("employee.json", "r") as file:
    result = json.load(file)
    print("file read successfully")

print(result)
print(type(result))
print(result["name"])
print(result["skills"])