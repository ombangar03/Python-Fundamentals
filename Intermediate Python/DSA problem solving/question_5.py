# Find the second largest number

def second_largest(numbers: list[int]) -> int | None:
    largest_number = numbers[0]
    second_large_number = numbers[0]

    for num in numbers:
        if num > largest_number:
            second_large_number = largest_number
            largest_number = num
        
        elif num == largest_number:
            continue

        elif num < largest_number:
            if second_large_number is None or num > second_large_number:
                second_large_number = num
            # print(second_large_number)
    
    return second_large_number


numbers = [10, 20, 4, 45, 99, 99]
second = second_largest(numbers)
print(second)



#second method
def second_largest(numbers: list[int]) -> int | None:
    largest = None 
    second_largest = None
    
    for num in numbers:
        if largest is None:
            largest = num

        elif num > largest:
            second_largest = largest
            largest = num
        
        elif num < largest:
            if second_largest is None or num > second_largest:
                second_largest = num

    return second_largest

numbers = [10, 20, 4, 45, 99, 99]
result = second_largest(numbers)
print(result)
print(second_largest([-10, -5, -20]))             # -10
print(second_largest([5, 5, 5]))                  # None
print(second_largest([10, 20]))     


# When a new largest number is found, the previous largest becomes the second largest.

# When a number is smaller than the largest but greater than the second largest,
#  it becomes the new second largest.