# A generator function uses yield instead of return
#  to produce values one at a time.

def countdown():
    yield 5
    yield 4
    yield 3
    yield 2
    yield 1


for num in countdown():
    print(num)

# Unlike return, yield pauses the function and remembers its state. 
# When the next value is requested, it continues from where it paused.

# What is a generator?
# A generator is a simple way to create an iterator.

numbers = [1, 2, 3, 4, 5]

# the yield keyword
# normal function we use return to give back

def greet():
    return "Hello"

print(greet())


def give_number():
    yield 1
    yield 2
    yield 3

result = give_number()

print(next(result))
print(next(result))
# print(next(result))



# . Generator with a for loop
# You don't need to call next() every time. You can use a for loop:


def give_number():
    yield 1
    yield 2
    yield 3
# the for loop automatically gets the next value until the generator finishes
for num in give_number():
    print(num)

# Why are generators useful?
# Suppose you want to generate 1 million numbers.

# Creating a list stores all 1 million numbers in memory:
numbers = list(range(1, 1000001))
# A generator can produce them one by one:
def generate_numbers():
    for num in range(1, 1000001):
        yield num