# age = 15
# if age < 18:
#     raise ValueError("Age must be 18 or above")

# print("Access granted")

# print("----------------------------------------------------")


class InsufficientBalanceError(Exception):
    pass

balance = 500
withdrawal = 1000

if withdrawal > balance:
    try:
        raise InsufficientBalanceError("Insufficient account balance")

    except InsufficientBalanceError as     e:
        print(e)
    
# Remember: We inherit from Exception to create a custom exception type,
#  not simply to raise an exception inside a class.


# We inherit from Exception because:
# - Exception is Python's built-in base class for application-level exceptions.
# - By inheriting from it, InsufficientBalanceError becomes a proper Python exception.
# - We can then raise it using raise and handle it using except

class InsufficientBalanceError(Exception):
    pass
try:
    raise InsufficientBalanceError("Low balance")
except Exception as e:
    print(e)

# Important concept: A parent exception handler can catch exceptions raised by its child exception classes.

# For example:
# - Exception → Parent
# - ValueError → Child
# - ZeroDivisionError → Child
# - InsufficientBalanceError → Your custom child