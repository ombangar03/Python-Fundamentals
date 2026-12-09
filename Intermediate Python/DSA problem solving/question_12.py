# Try to solve it using loops and lists. Don't use sorting.

# Hint: Think about this in two steps:
# 1. Collect all the non-zero numbers.
# 2. Add the required zeros at the end.

def move_zeros(numbers: list[int]) -> list[int]:

    move_nonzeros = []
    for num in numbers:
        if num != 0:
            move_nonzeros.append(num)
            # print(move_nonzeros)
    
    for num in numbers:
        if num == 0:
            move_nonzeros.append(num)
            
    
    return move_nonzeros


# numbers = [0, 1, 0, 3, 12]
numbers = [0, 0, 5, 2]
print(move_zeros(numbers))

print(move_zeros([1, 2, 3]))  # No zeros
print(move_zeros([0, 0, 0]))  # All zeros
print(move_zeros([])) 