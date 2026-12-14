# Next problem: Find the pair with a given sum
# Given a list and a target, find two numbers whose sum equals the target.

def find_pair(numbers: list[int], target:int) -> list[int] | None:
    seen = {}

    for i, num in enumerate(numbers):
        needed = target - num

        if needed in seen:
            return [seen[needed], i]

        else:
            seen[num] = i

    return None

numbers = [2, 7, 11, 15]
target = 9

print(find_pair(numbers, target))
print(find_pair([3, 2, 4], 6))
print(find_pair([3, 3], 6))
print(find_pair([1, 2, 3], 10))
