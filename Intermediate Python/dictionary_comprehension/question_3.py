# Filter and create a dictionary
numbers = [10, 15, 20, 25, 30, 35, 40]

# Create a dictionary where:
# - Only numbers greater than 20 are included.
# - Each number is the key.
# - Its square is the value.

result = {num: num ** 2 for num in numbers if num > 20}
print(result)