# Filter strings
names = ["Om", "Rahul", "Amit", "Pranav", "An"]

# Use filter() and a lambda to select names whose length is greater than 3.
result = list(filter(lambda name: len(name) > 3, names))
print(result)