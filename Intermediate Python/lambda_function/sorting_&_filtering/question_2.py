# Create a lambda function
# Create a lambda function named calculate that accepts two numbers and returns their sum.

calculate = lambda a, b: a + b   # is equivalent to: def calculate(a, b): return a + b
print(calculate(10, 20))

# One important concept
# A lambda function automatically returns the result of its expression.

# Use lambda for small, simple operations. 
# Use def when your function needs more complex logic or multiple statements.

