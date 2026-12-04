# What is a Python module?
# A module is simply a Python file (.py) that contains code.

# from tools import multiply, square
# from tools.calculators import multiply, square

# from calculations.basic import add
# calculations → package folder
# basic → module (basic.py)
# add → function inside that module

# from calculate import multiply, square
# import calculate as calc

# multiplication = calc.multiply(8, 3)
# print(multiplication)

# sq = calc.square(7)
# print(sq)

# result = add(10, 5)
# print(result)


# result = multiply(7, 6)
# print(multiply(7, 6))

# result = square(9)
# print(square(9))

# The important idea: __init__.py makes functions available directly from the package,
#  so main.py doesn't need to mention the internal module name.


# import calculator

# result = calculator.add(10, 20)
# print(result)


# from operations import multiply

# result = multiply(10, 3)
# print(result)


from greetings import greet

result = greet("Om")
print(result)