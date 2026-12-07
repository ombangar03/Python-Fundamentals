# Count positive numbers

def count_positive(numbers: list[int]) -> int:
    positive = 0
    for num in numbers:
        if num > 0:
            positive += 1
    return positive
            



numbers = [-5, 10, 0, 8, -2, 15, -1, 4]
positive_number = count_positive(numbers)
print(positive_number)