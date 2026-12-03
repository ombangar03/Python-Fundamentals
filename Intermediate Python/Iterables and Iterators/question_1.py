# map(), filter(), and zip(): All three return iterators


# What is an iterable?
# An iterable is an object that you can loop over, one item at a time.

numbers = [10, 20, 30]
itertor = iter(numbers)  
#Notice something important: the iterator remembers its position.

print(itertor)
print(next(itertor))
print(next(itertor))
print(next(itertor))

# When you call next() again, it doesn't start from the beginning. 
# It moves forward.
# quit()
name = "Python"
values = (1, 2, 3)
# A list, string, tuple, dictionary, and set are all common examples of iterables.

for num in numbers:
    print(num)

# numbers = [10, 20]

# iterator = iter(numbers)

# print(next(iterator))  # 10
# print(next(iterator))  # 20
# print(next(iterator))  # Error  'StopIteration'
 
# 2. What is an iterator?
# An iterator is an object that gives you values one at a time, 
# remembering where it left off.



"""
Iterable	                         
Can provide an iterator	            
Example: list, tuple, string	         
Usually reusable	                         
Use iter() to get an iterator	                     

Iterator
Provides values one at a time
Example: iter(list)
Usually consumed as you call next()
Use next() to get the next value
"""

numbers = [1,2,3]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))

for num in iterator:
    print(num)