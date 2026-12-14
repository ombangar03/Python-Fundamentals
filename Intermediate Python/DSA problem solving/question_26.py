# Find the majority element
# This is a common Python DSA interview question.

# Given a list of integers, find the element that appears more than n/2 times,
#  where n is the length of the list.


def majority_element(numbers: list[int]) -> int | None:
    count = {}

    for num in numbers:
        if num in count:
            count[num] += 1

        else:
            count[num] = 1
    
    n = len(numbers)
    for key, value in count.items():
        if value > n // 2:
            return key
    
    return None

numbers = [2, 2, 1, 2, 3, 2, 2]

print(majority_element(numbers))
print(majority_element(numbers = [1, 2, 3, 2, 4]))