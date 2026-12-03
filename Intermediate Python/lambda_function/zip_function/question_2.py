names = ["Om", "Rahul", "Amit"]
ages = [24, 25, 23]

result = list(zip(names, ages))
print(result)


# What zip() does
# It combines corresponding elements from multiple iterables into tuples.

# important point
# If the lists have different lengths, zip() stops at the shortest iterable.

# names = ["Om", "Rahul", "Amit"]
# ages = [24, 25]

# print(list(zip(names, ages)))

# [('Om', 24), ('Rahul', 25)]