# Next problem: Find the second smallest distinct number
# Given a list, find the second smallest distinct number without using min(), max(), sort() or sorted().

def second_smallest(numbers: list[int]) -> int | None:
    if not numbers:
        return None
        
    smallest_number = numbers[0]
    second_smallest = None


    for num in numbers:
        if num < smallest_number:
            second_smallest = smallest_number
            smallest_number = num 

        elif num == smallest_number:
            continue

        elif num > smallest_number:
            if second_smallest is None or num < second_smallest:
                second_smallest = num

    return second_smallest


numbers = [5, 2, 8, 1, 3]
print(second_smallest(numbers))

print(second_smallest([1, 1, 1, 2, 3]))
print(second_smallest([5, 4, 3, 2, 1]))
print(second_smallest([-5, -2, -8, -1]))
print(second_smallest([4, 4, 4]))