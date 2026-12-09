# Find the largest difference
# Given a list of numbers, 
# find the difference between the largest and smallest number.

def largest_difference(numbers: list[int]) -> int:

    if len(numbers) < 2:
        return 0

    largest = numbers[0]
    smallest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num
        
        elif num < smallest:
            smallest = num
    
    return largest - smallest


numbers = [7, 2, 9, 4, 1]
result = largest_difference(numbers)
print(result)