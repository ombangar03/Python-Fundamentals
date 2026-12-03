"""
lambda functions are commonly used in:
-> sorting data
-> filtering collection
-> Transforming values
-> Working with map() and filter()
---------------------------------------------------------------------
what is lambda function: it is small,anonymous function that can contain a single
expression.
"""

def square(num):
    return num ** 2

print(square(5))


sqaure = lambda num: num ** 2
print(square(5))

"""
Lambda syntax: 
lambda arguments: expression

lambda keyword used to create the function.
arguments - input to the function
expression - calculation or value returned.

"""


"""
Lambda with multiple arguments
"""
# a lambda function can accept multiple arguments

addition = lambda a, b: a + b
print(addition(10, 20))

# multiply lambda
multiply = lambda x, y: x * y
print(multiply(5, 4))

"""
Lambda with conditional expressions
You can also use if-else inside a lambda."""

check_number = lambda num: "Even" if num % 2 == 0 else "Odd"
print(check_number(10))
print(check_number(7))

"""
When should you use lambda?
Lambda is useful when you need a small function for a short operation.
"""

numbers = [1,2,3,4,5]
sqaures = list(map(lambda num: num * 2, numbers))
