# Convert values into a dictionary

names = ["om", "rahul", "amit", "sneha"]

# Create a dictionary where:
# - Each name is the key.
# - The length of the name is the value.
# - Convert each name to uppercase before using it as the key.

result = {name.upper(): len(name) for name in names}
print(result)