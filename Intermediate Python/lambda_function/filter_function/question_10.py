numbers = [12, 5, 18, 7, 20, 3, 25, 30]
# Use filter() and a lambda to select only numbers greater than 15.
result = list(filter(lambda num: num > 15, numbers))
print(result)