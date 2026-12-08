# Linear Search
# Given a list and a target number, find the index of that number.

# use enumerate() to get both the index and the number while looping.
def linear_search(number: list[int], target: int) -> int:
    for i in range(len(number)):
        if number[i] == target:
            return i
            # print(i)
    # 
    return -1


number = [10, 25, 30, 45, 50]
target = 30

result = linear_search(number, target)
print(result)

print(linear_search([10, 25, 30, 45, 50], 45))  # 3
print(linear_search([10, 25, 30, 45, 50], 99))  # -1
print(linear_search([], 10))                    # -1

# ---------------------------------------------------------------------------

#using enumerate: enumerate(numbers) gives you a pair during each iteration:
def linear_search(numbers: list[int], target: int) -> int:
    for index, num in enumerate(number):
        # print(index, num)
        if num == target:
            return index
    
    return -1

numbers = [10, 25, 30, 45, 50]
target = 30

result = linear_search(numbers, target)
print(result)