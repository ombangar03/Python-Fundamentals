# if __name__ == "__main__": — a very common Python pattern 
# used in real projects.

# It helps control whether code runs when you execute 
# a file directly or import it as a module

def multiply(a , b):
    return a * b

if __name__ == "__main__":
    print("Testing operations")
    print(multiply(5,4))