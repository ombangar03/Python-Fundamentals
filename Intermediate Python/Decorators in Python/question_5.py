# Decorators with return values

def start_decorator(func):
    def wrapper(*args, **kwargs):
        print("Starting...")
        result = func(*args, **kwargs)
        print("Finished...")
        return result
    return wrapper

@start_decorator
def add(a, b):
    return a + b

result = add(10, 20)
print(result)


# result = func(*args, **kwargs) — collect the original function's answer.
# return result — pass that answer back to whoever called the decorated function.


def decorator(func):
    def wrapper(*args, **kwargs):
        # Extra behavior
        result = func(*args, **kwargs)
        # Extra behavior
        return result

    return wrapper