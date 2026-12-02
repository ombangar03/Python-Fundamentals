# What is a nested list comprehension?
# -> A nested list comprehension is a list comprehension that contains
# more than one for loop.

numbers = [1,2,3]
letters = ["A","B"]

result = [(num, letter) for num in numbers for letter in letters]
print(result)

# for num in numbers:
#     for letter in letters:
#         result.append((num, letter))

# print(result)


matrix = [[1, 2], [3, 4], [5, 6]]

result = [num for row in matrix for num in row]

# for row in matrix:
#     for num in row:
#         result.append(num)

print(result)


# Flatten a nested list
numbers = [[10, 20], [30, 40], [50, 60]]

answer = [num for row in numbers for num in row]
print(answer)

# Create a single list containing only the numbers greater than 25.
numbers = [[10, 15, 20], [25, 30, 35], [40, 45, 50]]
result1 = [num for row in numbers for num in row if num > 25]
print(result1)