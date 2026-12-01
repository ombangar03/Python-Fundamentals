# Next topic: JSON File Handling
# JSON (JavaScript Object Notation) is widely used in Python backend development, 
# especially with FastAPI and REST APIs.


# Function	     Purpose
# json.dump() 	Write Python data into a JSON file
# json.load() 	Read JSON data from a file


# Python dictionary:
# employee = {
#     "name": "Rahul",
#     "age": 25,
#     "is_active": True
# }

# Notice the differences:
# Python	JSON
# True	    true
# False	    false
# None	     null

# Python's json module
# Python has a built-in JSON module.

import json

# Function	          Purpose
# json.dumps()	    Python object → JSON string
# json.loads()	   JSON string → Python object
# json.dump()	       Python object → JSON file
# json.load()	        JSON file → Python object

student = {
    "name": "Amit",
    "age": 22,
    "passed": True
}

result = json.dumps(student)
print(type(student))
print(type(result))


json_data = '{"name": "Amit", "age": 22, "passed": true}'

result = json.loads(json_data)

print(result)

print(type(result))

# json.loads() converts a JSON string into a Python dictionary.
# JSON true becomes Python True.

# Function	Conversion
# dumps()	Dictionary → JSON string
# loads()	JSON string → Dictionary