# Creating your own iterator in Python
# use a simple example: an iterator that returns numbers from 1 to 3.

"""The two special methods
To create an iterator class, we usually implement:
- __iter__() — returns the iterator object itself.
- __next__() — returns the next value.
 When there are no more values, it raises StopIteration.
 These are called dunder methods (double underscore methods).
 """
 #eg

# class Counter:
#     def __init__(self, limit):
#         self.current = 1
#         self.limit = limit

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.current <= self.limit:
#             value = self.current
#             self.current += 1
#             return value
#         else:
#             raise StopIteration

# counter = Counter(3)

# for num in counter:
#     print(num)

# Exercise 26 — Build your own iterator
# Create a class called Countdown.

# Requirements:
# - Initialize current to 5.
# - Implement __iter__().
# - Implement __next__().
# - Return numbers from 5 down to 1.
# - After returning 1, raise StopIteration.

class Countdown:
    def __init__(self, limit):
        self.current = 5

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= 1:
            value = self.current
            self.current -= 1
            return value
        
        raise StopIteration

number = Countdown(5)

for num in number:
    print(num)


"""You implemented the key parts correctly:
- __init__() initializes current to 5.
- __iter__() returns the iterator itself.
- __next__() returns the current number, then decrements it.
- When current becomes 0, it raises StopIteration."""