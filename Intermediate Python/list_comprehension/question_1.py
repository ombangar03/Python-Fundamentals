# List Comprehension: List Comprehension are one of the most useful 
# feature of python. They allow you to create a new list from an existing iterable
# in an compact and readable way

# they are commonly used in real-world Python development, data processing, and interview
# problem.

# why do we need list comprehension:
# -> suppose you have a list of number and want to create another list containing their squares.

numbers = [1,2,3,4,5,6]


# for num in numbers:
#     squares.append(num ** 2)

# print(squares)

# list comprehension
squares = [num ** 2 for num in numbers]
print(squares)

#even numbers
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)
# the if condition comes after the for loop in a list comprehension.

# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)

# print(even_numbers)



# 4. Transform and filter together
# You can also filter numbers and transform them at the same time.
# Get the squares of only the even numbers.
numberss = [1,2,3,4,5,6]

result = [num ** 2 for num in numbers if num % 2 == 0]
print(result)

