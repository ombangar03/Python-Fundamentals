# functools.wraps
# A small problem with decorators
from functools import wraps

def start_decorator(func):
    @wraps(func)  #It tells Python to preserve the original function's information.
    def wrapper(*args, **kwargs):
        print("Starting..")
        result = func(*args, **kwargs)
        print("Finished")
        return result

    return wrapper

@start_decorator
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
print(add.__name__)
print(add.__doc__)


