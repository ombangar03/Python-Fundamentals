# Count the frequency of each number

def count_frequency(numbers: list[int]) -> dict[int, int]:
    count = {}
    for num in numbers:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    return count

numbers = [1, 2, 2, 3, 1, 1, 4]
result = count_frequency(numbers)
print(result)