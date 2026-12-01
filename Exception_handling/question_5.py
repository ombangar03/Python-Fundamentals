try:
    number = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("This block always executes")

print("program completed")

print("----------------------------------------------------")

try:
    number = 10 / 2
    print(number)

except ZeroDivisionError:
    print("Error occurred")
finally:
    print("Execution completed")

print("----------------------------------------------------")

