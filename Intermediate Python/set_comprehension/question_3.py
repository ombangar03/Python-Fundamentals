numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = {num for num in numbers if num % 2 == 0}
print(even_numbers)
# One thing to remember: sets are unordered collections. 
# The order in which elements appear when printed is not guaranteed.

words = ["python", "java", "go", "python", "ruby", "java", "c"]
# Create a set containing the lengths of all unique word lengths.
unique_length = {len(word) for word in words}
print(unique_length)



# Unique even squares
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
even_unique_numbers = {num ** 2 for num in numbers if num % 2 == 0}
print(even_unique_numbers)