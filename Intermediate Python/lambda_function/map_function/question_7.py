# Convert strings to integers
numbers = ["10", "20", "30", "40", "50"]

result = list(map(int, numbers))
print(result)

# map() takes each string from numbers.
# It passes each string to int().
# list() converts the map iterator into a list.