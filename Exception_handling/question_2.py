a = 10
b = 0

try:
    result = a/b
    print(result)

except ZeroDivisionError:
    print("cannot divide by zero")

print("program finished")