# Count even numbers

def count_even(numbers: list[int]) -> int:
    even = 0
    for num in numbers:
        if num % 2 == 0:
            even += 1
            # print(even)
    return even

numbers = [1, 2, 3, 4, 5, 6, 8, 10]
even_num = count_even(numbers)
print(even_num)
