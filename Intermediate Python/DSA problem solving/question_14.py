# Count how many times a number appears
# You have a list and a target number. 
# Return how many times the target appears.

def count_target(numbers: list[int], target: int) -> int:
    # pass
    count = 0
    for num in numbers:
        if target == num:
            count += 1
    
    return count

numbers = [1, 2, 3, 2, 4, 2]
target = 2

print(count_target(numbers, target))