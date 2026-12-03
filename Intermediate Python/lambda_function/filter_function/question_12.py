# Filter with a condition
numbers = [10, 15, 20, 25, 30, 35, 40]

# Use filter() and lambda to select numbers that are:
# - Greater than 20
# - Divisible by 5

result = list(filter(lambda num: num % 5 == 0 and num > 20, numbers))
print(result)