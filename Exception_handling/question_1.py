# numbers = [10, 20, 30]

# print(numbers[5])
# index error: index out of range
# print("program completed")


# Exception handling: suppose we dont want our application to stop unexpectedly when
# an error occurs

numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Invalid list index")

print("program completed")
 
