# Find the largest number in a list



def find_largest(numbers: list[int]) -> int:
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

numbers = [12, 45, 7, 89, 23, 56]
largest_number = find_largest(numbers)
print(largest_number)