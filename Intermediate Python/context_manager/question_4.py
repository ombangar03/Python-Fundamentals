# Context Managers — Using contextlib

from contextlib import contextmanager

@contextmanager
def my_context():
    print("Opening")

    try:
        yield
    finally:
        print("Closing")


with my_context():
    print("Inside the context")

