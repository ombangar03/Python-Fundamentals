# Rotate a list to the right by K positions
def reverse_part(numbers, left, right):
    while left < right:
        numbers[left], numbers[right] = numbers[right], numbers[left]
        left += 1
        right -= 1


    
def rotate_right_k(numbers: list[int], k: int) -> list[int]:

    if not numbers:
        return []

    k = k % len(numbers)

    # Step 1: Reverse entire list
    reverse_part(numbers, 0, len(numbers) - 1)

    # Step 2: Reverse first k elements
    reverse_part(numbers, 0, k - 1)

    # Step 3: Reverse remaining elements
    reverse_part(numbers, k, len(numbers) - 1)

    return numbers


numbers = [1, 2, 3, 4, 5]
k = 2

print(rotate_right_k([1, 2, 3, 4, 5], 2))
print(rotate_right_k([1, 2, 3, 4, 5], 7))
print(rotate_right_k([10, 20, 30], 1))
print(rotate_right_k([], 3))
print(rotate_right_k([1, 2, 3], 0))


