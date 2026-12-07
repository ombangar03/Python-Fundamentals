# How does a context manager work internally?

"""A context manager uses two special methods:
- __enter__() — runs when you enter the with block.
- __exit__() — runs when you leave the with block.

Think of it like this:
- __enter__() → Start
- Code inside with → Work
- __exit__() → Cleanup
"""

class MyContext:

    def __enter__(self):
        print("Starting.")
        

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            print("Error handled")
            return True

        # print(exc_type)
        # print(exc_value)
        # print("Cleaning Up.")

# exc_type — the type of error, such as ValueError
# exc_value — the error message or exception object
# traceback — information about where the error occurred


# Next concept: What happens when an error occurs?
with MyContext() as message:
    # print(message)
    raise ValueError("Test Error.")    

# __enter__() starts the context and can return a value.
# __exit__() runs when the with block finishes.
# It receives exception information if an error occurs.
# Returning True from __exit__() suppresses that exception.