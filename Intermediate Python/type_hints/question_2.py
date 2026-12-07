"""Your exercise
Write these two functions using type hints.

Exercise 1: Create a function multiply that accepts two integers and returns an integer.

Exercise 2: Create a function is_even that accepts an integer and returns a boolean.

Use type hints for both parameters and return values."""

#exercise 1
def multiply(a: int, b:int) -> int:
    return a * b

#exercise 2
def is_even(num: int) -> bool:
    return num % 2 == 0


result = multiply(5, 4)
print(result)
answer = is_even(18)
print(answer)