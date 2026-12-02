. Set comprehension automatically removes duplicates
numbers = [1, 2, 2, 3, 3, 4, 5, 5]
result = {num for num in numbers}
print(result)


# You can also transform values and remove duplicates at the same time.
numbers = [1, 2, 2, 3, 3, 4]
res = {num ** 2 for num in numbers}
print(res)
