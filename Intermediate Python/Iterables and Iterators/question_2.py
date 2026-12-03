# Understand the iterator
# Try to predict the output first, then run the code:

numbers = [5, 10, 15, 20]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))  #Calling next(iterator) again raises StopIteration.


numbers = [100, 200, 300]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))

iterator_2 = iter(numbers)

print(next(iterator_2))


numbers = [10, 20, 30]
iterator = iter(numbers)

print(next(iterator))

numbers.append(40)
print(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
# A list iterator can see items appended to the list while it is being iterated, 
# as long as it hasn't reached the end yet.