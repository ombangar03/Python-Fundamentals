import json

student = {
    "name": "Amit",
    "marks":  85,
}

with open("student.json", "w") as file:
    json.dump(student, file)

with open("student.json", "r") as file:
    result = json.load(file)

print(result["marks"])
print(type(result))



# Function	                     Conversion	                     Works with
# dumps()	Python object → JSON string	                   String
# loads()	JSON string → Python object	                 String
# dump()	Python object → JSON file	                     File
# load()	JSON file → Python object	                     File

