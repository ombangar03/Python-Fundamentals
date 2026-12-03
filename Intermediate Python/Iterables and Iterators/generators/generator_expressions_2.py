# Generator expressions
# A generator expression is a short way to create a generator.

# numbers = [1,2,3,4,5]

# result = [num * 2 for num in numbers]
# print(result)

# generator expression.
numbers = [1, 2, 3, 4, 5]
result = (num * 2 for num in numbers)
print(list(result))


# List comprehension	            Generator expression
# Uses []	                        Uses ()
# Creates a list	                Creates a generator
# Stores all results	            Gives results one at a time
# Can be reused	                Gets consumed as you iterate



# List comprehension
# squares = [num ** 2 for num in range(1, 6)]

# Generator expression
# squares_gen = (num ** 2 for num in range(1, 6))


