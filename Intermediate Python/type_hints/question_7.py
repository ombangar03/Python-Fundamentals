# Next: TypedDict
# In backend development, we often work with dictionaries that have a fixed structure, 
# such as user data returned from an API
from typing import TypedDict

class User(TypedDict):
    name: str
    age: int
    is_active: bool


def get_user() -> User:
    return {
        "name": "Om",
        "age": 24,
        "is_active": True
    }

print(get_user())


# Your exercise
# Create a TypedDict called Employee with these fields:
# - name: string
# - employee_id: integer
# - salary: integer
# Then create a function called get_employee that returns an Employee dictionary

class Employee(TypedDict):
    name: str
    employee_id: int
    salary: int


def get_employee() -> Employee:
    return {
        "name": "Rahul",
        "employee_id": 8020,
        "salary": 30000
    }

print(get_employee())


"""What you've learned in Type Hints
You have now practiced:
- Basic types: int, str, bool
- Lists: list[int]
- Dictionaries: dict[str, int]
- Tuples: tuple[str, int, int]
- Optional return values: int | None
- Any type: Any
- Fixed dictionary structure: TypedDict"""