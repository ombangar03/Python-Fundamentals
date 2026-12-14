# Rotate a list to the right by one position
# Given a list, move its last element to the beginning.

def rotate_right(numbers: list[int]) -> list[int]:

    if not numbers:
        return []
    
    last_element = numbers.pop()

    numbers.insert(0, last_element)

    return numbers

numbers = [1, 2, 3, 4, 5]

print(rotate_right(numbers))
print(rotate_right(numbers = [10, 20, 30]))