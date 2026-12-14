# Find the intersection of two arrays
# You've already solved finding common elements, 
# but now let's add one condition.

# Given two lists, return their common unique elements.

def intersection(list_1: list[int], list_2: list[int]) -> list[int]:
    result = []

    for num in list_1:
        if num in list_2 and num not in result:
            result.append(num)

    return result


list_1 = [1, 2, 2, 3, 4]
list_2 = [2, 2, 4, 5]

print(intersection(list_1, list_2))