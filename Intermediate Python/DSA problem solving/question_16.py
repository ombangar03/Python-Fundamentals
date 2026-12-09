# remove duplicates while preserving the original order.

def remove_duplicates(numbers: list[int]) -> list[int]:

    unique_numbers = []

    for num in numbers:
        if num not in unique_numbers:
            unique_numbers.append(num)
    
    return unique_numbers


# numbers = [1, 2, 2, 3, 1, 4, 3]
numbers = [5, 5, 5, 2, 2, 1]

result = remove_duplicates(numbers)
print(result)