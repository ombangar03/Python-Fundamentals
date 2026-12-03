# Iterator with map()
numbers = [1, 2, 3, 4]

result = map(lambda num: num * 2, numbers)
print(next(result))
print(next(result))
# print(next(result))
print(list(result))

# Important: An iterator gets consumed as you retrieve values from it. 
# It doesn't restart automatically.