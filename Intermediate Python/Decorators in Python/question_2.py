def my_decorator(func):
    def wrapper():
        print("before the function.")
        func()
        print("After the function.")
    
    return wrapper

@my_decorator
def greet():
    print("hello!")

# greet = my_decorator(greet)
greet()


