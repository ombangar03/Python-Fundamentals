# 1. What are Type Hints?
# Type hints tell us what type of value a variable, 
# function parameter, or function return value is expected to have.

# witout type hints
def add(a, b):
    return a + b


# with type hints 
def add(a: int, b: int) -> int:
    return a + b

"""a: int	a is expected to be an integer
b: int	b is expected to be an integer
-> int	The function is expected to return an integer"""

result = add(10, 20)
print(result)

# Important point
# Type hints do not automatically stop incorrect values.

def add(a: int, b: int) -> int:
    return a + b

print(add("Hello ", "world"))
# Why? Because type hints are mainly used for readability, 
# editor support, and tools that check types.
#  Python does not enforce them automatically.

# type hints with different types.
def greet(name: str) -> str:
    print("Hello " + name)

result = greet("Om")
print(result)



# 
def is_adult(age: int) -> bool:
    return age >= 18

age = is_adult(19)
print(age)