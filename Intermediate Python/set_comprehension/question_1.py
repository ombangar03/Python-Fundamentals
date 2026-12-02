'''set comprehensin'''
# A set is a collection of unique elements.

numbers = [1, 2, 2, 3, 4, 4, 5]

unique_number = set(numbers)
print(unique_number)   # duplicate values are automatically removed.

"""A set is useful when you need to:
- Remove duplicates
- Store unique values
- Perform mathematical set operations"""

# 2. What is a set comprehension?
# A set comprehension creates a set using a compact syntax.

# It looks like a list comprehension,
#  but uses curly braces instead of square brackets.

# numbers = [1, 2, 3, 4, 5]

# squares = {num ** 2 for num in numbers}
# print(squares)

# List comprehension
# [num ** 2 for num in numbers]

# Dictionary comprehension
# {num: num ** 2 for num in numbers}

# Set comprehension
# {num ** 2 for num in numbers}




