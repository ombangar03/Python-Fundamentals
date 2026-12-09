# Find the missing number
# You are given a list containing numbers from 1 to n, 
# but one number is missing.

# Find and return the missing number.

# Hint: The list contains numbers from 1 to n, where n is the length of the list plus one. 
# Think about how you could check which number from that range is not present.

def find_missing_number(numbers: list[int]) -> int:
    
    n = len(numbers) + 1

    for num in range(1, n + 1):
        if num not in numbers:
            return num



# numbers = [1, 2, 4, 5]
numbers = [2, 3, 1, 5]

print(find_missing_number(numbers))