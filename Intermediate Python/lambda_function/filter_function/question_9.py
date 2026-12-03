# filter() — 
# used when you want to select elements from an iterable based on a condition.

#basic examples. 
numbers = [1,2,3,4,5,6,7,8]

# def is_even(num):
#     return num % 2 == 0
# result = list(filter(is_even, numbers))
# print(result)


# Using filter() with lambda
# numbers = [1,2,3,4,5,6,7,8]
result = list(filter(lambda num: num % 2 == 0, numbers))
print(result)

# Remember the difference:
# - map() transforms every element.
# - filter() selects elements that satisfy a condition.