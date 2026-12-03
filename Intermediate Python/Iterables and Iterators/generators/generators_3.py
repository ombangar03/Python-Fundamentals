# Your turn
# Create a generator function called even_numbers().

# Requirements:
# - Use a for loop.
# - Generate even numbers from 2 to 10.
# - Use yield to return each number.
# - Print the values using a for loop.


def even_numbers():
    for num in range(2, 11, 2):
        yield num

for value in even_numbers():
    print(value)