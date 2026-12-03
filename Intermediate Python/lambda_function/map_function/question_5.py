"""
The map() function: which is commonly used to transform data
-> it applies a function to every item in a iterable
"""

numbers = [1,2,3,4,5]

# squares = []

# for num in numbers:
#     squares.append(num ** 2)
# print(squares)

# we can do same thing using map()
# syntax: map(function, iterable)
result = map(lambda num: num ** 2, numbers)
print(list(result))

# using map() with normal function: 
# you dont have to use lambda

def sqaure(num):
    return num ** 2

numbers = [1,2,3,4,5]
result = list(map(sqaure, numbers))
print(result)
# Notice that we pass square, not square().
# - square means the function itself.
# - square() means call the function immediately.


# map() with multiple iterables: 
numbers_1 = [10,20,30]
numbers_2 = [1,2,3]

result = list(map(lambda a, b: a + b, numbers_1, numbers_2))
print(result)


