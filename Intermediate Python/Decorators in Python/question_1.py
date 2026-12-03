# Decorators in Python
# 1. What is a decorator?
# -> A decorators is a function that adds extra behavior to another function
# without changing the original function's code.


def outer():
    def inner():
        print("hello from the inner function.")
    
    inner()

outer()

# Functions can be passed as arguments
def greet():
    print("hello!")

def call_function(func):
    func()

call_function(greet)