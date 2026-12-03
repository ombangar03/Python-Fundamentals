# Exercise 34 — Your first decorator
# Try to write a decorator called start_decorator.

# Requirements:
# 1. It should accept a function.
# 2. Inside it, create a wrapper() function.
# 3. The wrapper should print "Starting...".
# 4. Then call the original function.
# 5. Return the wrapper.


def start_decorator(func):
    def wrapper():
        print("Starting")
        func()
        print("Finished")

    return wrapper

@start_decorator
def say_hello():
    print("Hello Om!")

say_hello()
