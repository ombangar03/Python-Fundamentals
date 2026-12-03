# map() with two lists

numbers_1 = [1,2,3,4]
numbers_2 = [10, 20, 30, 40]

result = list(map(lambda a, b: a + b, numbers_1, numbers_2))
print(result)

# map() passes corresponding elements from both lists to the lambda function.