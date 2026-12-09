# bubble sort
def bubble_sort(numbers: list[int]) -> list[int]:
    for pass_num in range(len(numbers) -1):
        for i in range(len(numbers) -1):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
    
    return numbers


# numbers = [4, 2, 3]
numbers = [5, 3, 8, 1, 2]   
print(bubble_sort(numbers))

print(bubble_sort([4, 2, 3]))
print(bubble_sort([1, 2, 3]))

# First: Understand the problem using a small example.

# Second: Write the steps in plain English.

# Third: Convert only one step into Python.

# Fourth: Dry-run the code with actual values.

# Fifth: Write the complete function independently.

