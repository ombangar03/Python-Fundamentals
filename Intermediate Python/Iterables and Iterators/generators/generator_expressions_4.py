# Generator expression with strings
names = ["Om", "Rahul", "Amit", "Pranav", "An"]

# Use a generator expression to:
# - Select names with more than 3 characters.
# - Convert each selected name to uppercase.
# - Print the values using list().

result = (name.upper() for name in names if len(name) > 3)
print(list(result))