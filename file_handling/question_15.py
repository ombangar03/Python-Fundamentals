# Next: Handling JSON errors

import json

data = '{"name": "Rahul", "age": 25'

try:
    result = json.loads(data)
    print(result)

except json.JSONDecodeError:
    print("Invalid JSON format")

    