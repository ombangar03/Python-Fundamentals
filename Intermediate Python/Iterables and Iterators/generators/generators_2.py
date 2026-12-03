# Exercise 27 — Your first generator
# Create a generator function called my_generator().

# Requirements:
# - Use yield.
# - Generate the numbers 10, 20, and 30.
# - Use a for loop to print the values.

def my_generator():
    yield 10
    yield 20
    yield 30


for num in my_generator():
    print(num)

# Remember: yield gives a value and pauses the function. 
# return gives a value and ends the function.


# Exercise 28 — Generator with a loop
# So far, you wrote yield three times manually.

# But what if you want to generate numbers from 1 to 5? Instead of writing five yield statements, 
# we can use a loop inside the generator.

def generate_numbers():
    for num in range(1, 4):
        yield num

for value in generate_numbers():
    print(value)