# What is a dictionary comprehension?
# A dictionary stores data in key-value pairs.


# Create a dictionary where keys are numbers and values are their squares.

numbers = [1,2,3,4,5]

square = {num: num ** 2 for num in numbers}
print(square)

# # List comprehension
# [num ** 2 for num in numbers]

# # Dictionary comprehension
# {num: num ** 2 for num in numbers}