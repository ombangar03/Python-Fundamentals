# Tuple type hints
# A tuple is similar to a list, but it is usually used when the number
#  of items and their positions are fixed.

student = ("om", 24, 85)

# We can add a type hint like this:
student: tuple[str, int, int] = ("om", 24, 85)

"""Your exercise
Write a function called get_student that accepts and returns a tuple containing:
- Student name: string
- Age: integer
- Marks: integer"""

def get_student(student: tuple[str, int, int]) -> tuple[str, int, int]:
    return student

result = get_student(("Om", 24, 85))
print(result)


# Type hints with Any
from typing import Any

def display_data(data: Any) -> Any:
    return data


print(display_data(100))
print(display_data("Hello"))
print(display_data([1,2,3,4]))