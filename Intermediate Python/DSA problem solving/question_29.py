# Find the first non-repeating number
# Given a list of integers, return the first number that appears exactly once.

def first_non_repeating(numbers: list[int]) -> int | None:
    count = {}

    for num in numbers:
        if num in count:
            count[num] += 1

        else:
            count[num] = 1

    for num in numbers:
        if count[num] == 1:
            return num 
    
    return None

numbers = [4, 5, 1, 2, 1, 4, 5]
print(first_non_repeating(numbers))