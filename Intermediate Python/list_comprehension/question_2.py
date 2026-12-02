# Find the squares of odd numbers
numbers = [10, 15, 20, 25, 30, 35, 40]

odd_numbers = [num ** 2 for num in numbers if num % 2 != 0]
print(odd_numbers)


