# Generator with next()

def generate_numbers():
    for num in range(1, 6):
        yield num * 10

result = generate_numbers()
print(next(result))
print(next(result))
print(next(result))
print(next(result))



# Generator and list()
def generate_numbers():
    for num in range(1, 6):
        yield num * 10

result = generate_numbers()
print(list(result))
print(list(result))


# Why?
# - The first list(result) collects all the values from the generator.
# - After that, the generator is exhausted.
# - The second list(result) has no values left, so it returns an empty list.

# To use the values again, create a new generator:
result = generate_numbers()