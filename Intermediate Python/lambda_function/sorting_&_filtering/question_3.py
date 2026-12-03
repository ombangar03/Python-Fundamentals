# Lambda with a condition
# Create a lambda function named check_number that accepts one number and returns:
# "Positive" if the number is greater than 0
# "Zero or Negative" otherwise

check_number = lambda num: "Positive" if num > 0 else "Zero or Negative"
print(check_number(5))
print(check_number(-3))
print(check_number(0))