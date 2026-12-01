import json

# data = '{"name": "Rahul", "age": 25}'

# result = json.loads(data)

# print(result["name"])
# print(result["age"] + 5)


# json.dump() — Writing JSON into a file

employee = {
    "name": "Rahul",
    "age": 25,
    "salary": 30000
}

with open("employee.json", "w") as file:
    json.dump(employee, file, indent=4)


# What does indent=4 do?

# It formats the JSON with indentation, making it easier for humans to read. 
# Without it, the JSON is generally written on one line.


# json.load() — Reading JSON from a file
with open("employee.json", "r") as file:
    data = json.load(file)

print(data)
print(type(data))


# Function	Conversion
# dumps()	Dictionary → JSON string
# loads()	JSON string → Dictionary


# Function	          Purpose
# json.dumps()	    Python object → JSON string
# json.loads()	   JSON string → Python object
# json.dump()	       Python object → JSON file
# json.load()	        JSON file → Python object