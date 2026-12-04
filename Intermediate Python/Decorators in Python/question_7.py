"""
functools.wraps helps the wrapper keep the original function's information, such as:
- Function name
- Documentation
- Other metadata
"""


from functools import wraps

def start_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting")
        result = func(*args, **kwargs)
        print("Finished")
        return result
    
    return wrapper


@start_decorator
def greet(name):
    """This function greets a person"""
    print("Hello", name)

print(greet.__name__)
print(greet.__doc__)