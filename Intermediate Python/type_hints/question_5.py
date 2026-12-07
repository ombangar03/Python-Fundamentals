# 1. Dictionary type hints
# A dictionary stores data as key-value pairs.

students = {
    "name": "Om",
    "age": 24,
    "marks": 85
}

# We can add type hints to tell Python
#  what types the keys and values are expected to have.

# dict[str, int]
# - str means dictionary keys are expected to be strings.
# - int means dictionary values are expected to be integers.

marks: dict[str, int] = {
    "Om": 85,
    "Amit": 90,
    "Rahul": 78
}   #he student's name is a string, and marks are integers.


# Dictionary with different value types

student: dict[str, str | int | bool] = {
    "name": "Om", 
    "age": 24,
    "is_active": True
}  # str | int | bool means the value can be a string, integer, or boolean.


"""Your exercise
Write a function called get_student_marks.

It should:
- Accept a dictionary where student names are strings and marks are integers.
- Return the same dictionary.
- Use type hints for the parameter and return value."""

def get_student_marks(marks: dict[str, int]) -> dict[str, int]:
    return marks

dictionary = get_student_marks({
    "Om": 85,
    "Amit": 90,
    "Rahul": 78
})

print(dictionary)


# marks: dict[str, int] — accepts a dictionary with string keys and integer values.
# -> dict[str, int] — returns a dictionary with string keys and integer values.
# return marks — returns the dictionary passed to the function.

