# Find duplicate elements

def find_duplicates(numbers: list[int]) -> list[int]:
    seen = []
    duplicates = []
    for num in numbers:
        if num not in seen:
            seen.append(num)
        elif num not in duplicates:
            duplicates.append(num) 
    return duplicates

numbers = [1, 2, 3, 2, 4, 5, 1]
result = find_duplicates(numbers)
print(result)