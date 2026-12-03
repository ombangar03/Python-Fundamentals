# Filter with a condition
numbers = [10, 15, 20, 25, 30, 35, 40]

# Use filter() and lambda to select numbers that are:
# - Greater than 20
# - Divisible by 5

result = list(filter(lambda num: num % 5 == 0 and num > 20, numbers))
print(result)


# filter()
# filter(function, iterable)

# - The function checks each element.
# - If it returns True, the element is kept.
# - If it returns False, the element is skipped.
# - filter() returns an iterator, so we often wrap it with list().