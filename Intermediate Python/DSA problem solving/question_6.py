# Reverse a list

def reverse_list(numbers: list[int]) -> list[int]:
    reverse_number = []
    for i in range(len(numbers)-1, -1, -1):
        reverse_number.append(numbers[i])
    
    return reverse_number



numbers = [10, 20, 30, 40, 50]
print(reverse_list(numbers))
