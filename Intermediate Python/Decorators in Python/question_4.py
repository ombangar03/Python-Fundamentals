# Decorators with function arguments
def greet(name):
    print("Hello", name)

greet("Om")

# Understanding *args
# In simple words, 
# *args allows a function to accept multiple positional arguments.

def show(*args):
    print(args)

show("Om", 24, "Python")

# args collects the arguments into a tuple.

# 2. Use it in a decorator

# *args accepts positional arguments, like "Om".
# **kwargs accepts named arguments, like name="Om".
# func(*args, **kwargs) passes those arguments to the original function

def start_decorator(func):
    def wrapper(*args, **kwargs):
        print("Starting")
        func(*args, **kwargs)
        print("Finished")
    
    return wrapper

@start_decorator
def greet(name):
    print("Hello", name)

greet("Om")