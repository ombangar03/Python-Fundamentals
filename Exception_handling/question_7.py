try:
    number = int("hello")

# except Exception:
#     print("something went wrong")

except ValueError:
    print("Invalid Error")

except Exception:
    print("something went wrong")

# Important interview concept: Always place specific exception handlers before general ones.