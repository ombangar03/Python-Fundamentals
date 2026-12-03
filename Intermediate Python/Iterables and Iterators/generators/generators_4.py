# Exercise 29 — Generator with a condition
numbers = [10, 15, 20, 25, 30, 35, 40]
"""Create a generator function called generate_numbers() that:
1. Loops through the numbers list.
2. Selects only numbers greater than 20.
3. Uses yield to give back each selected number.
4. Prints the values using a for loop."""

def generate_numbers():
    for num in numbers:
        if num > 20:
            yield num

for value in generate_numbers():
    print(value)


# for — goes through each number.
# if — checks whether the number is greater than 20.
# yield — gives back each matching number one at a time.


# One important thing to remember
# A generator doesn't run its code when you simply call the function:

# result = generate_numbers()
# This creates a generator object. 
# The code starts running when you ask for values using next() or a for loop.