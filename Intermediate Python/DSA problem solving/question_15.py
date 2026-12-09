# Find the common elements in two lists
# Given two lists, return the numbers that appear in both lists.


def find_common(list_1: list[int], list_2: list[int]) -> list[int]:
    
    common_elements = []

    for num in list_1:
        if num in list_2:    # and num not in common_elements: for unique elements
            common_elements.append(num)
    
    return common_elements


# list_1 = [1, 2, 3, 4, 5]
# list_2 = [3, 4, 5, 6, 7]
list_1 = [1, 2, 2, 3]
list_2 = [2, 3, 4]
result = find_common(list_1, list_2)
print(result)
