# Find the smallest number

def find_smallest(numbers: list[int]) -> int:
    smallest_num = numbers[0]
    for num in numbers:
        if num < smallest_num:
            smallest_num = num
    
    return smallest_num

numbers = [12, 45, 7, 89, 23, 56]
small_num = find_smallest(numbers)
print(small_num)










numbers = [12, 45, 7, 89, 23, 56]