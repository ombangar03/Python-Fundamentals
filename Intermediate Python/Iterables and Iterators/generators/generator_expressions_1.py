# generator expressions 
# — a shorter way to create simple generators, similar to list comprehensions.

numbers = [1, 2, 3, 4, 5]

result = (num * 2 for num in numbers)
# Notice the parentheses () instead of square brackets [].
print(next(result))
print(next(result))

# [num * 2 for num in numbers] creates a list.
# (num * 2 for num in numbers) creates a generator.

