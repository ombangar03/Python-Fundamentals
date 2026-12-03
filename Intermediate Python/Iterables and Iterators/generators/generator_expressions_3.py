# List comprehension
# squares = [num ** 2 for num in range(1, 6)]

# Generator expression
# squares_gen = (num ** 2 for num in range(1, 6))


# Generator expression with a condition
numbers = [1,2,3,4,5,6]
result = (num for num in numbers if num % 2 == 0)
print(list(result))


numbers = [3, 5, 8, 10, 12, 15]
"""Use a generator expression to:
1. Select numbers greater than 7.
2. Multiply each selected number by 2.
3. Store the result in a variable called result.
4. Print the values using list(result)."""

result = (num * 2 for num in numbers if num > 7)
print(list(result))