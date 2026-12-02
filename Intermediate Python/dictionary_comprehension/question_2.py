# Dictionary comprehension with conditions

numbers = [1,2,3,4,5,6]

even_square = {num: num ** 2 for num in numbers if num % 2 == 0}
print(even_square)

# convert two list into a dictionary
names = ["Om", "Rahul", "Amit"]
ages = [24, 25, 23]

#zip() _ lets us iterate over two lists together.
combine = {name: age for name, age in zip(names, ages)}
print(combine)


# Create a dictionary of cubes
numbers = [2, 3, 4, 5, 6]
result = {num: num ** 3 for num in numbers}
print(result)