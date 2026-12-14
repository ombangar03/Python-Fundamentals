# Find the maximum consecutive ones
# This is another common interview problem.

# Given a list containing only 0 and 1, 
# find the maximum number of consecutive 1s.

def max_consecutive_ones(numbers: list[int]) -> int:

    count = 0
    max_count = 0

    for num in numbers:
        if num == 1:
            count += 1

            if count > max_count:
                max_count = count
        
        else:
            count = 0
    

    return max_count 




numbers = [1, 1, 0, 1, 1, 1]
print(max_consecutive_ones(numbers))

print(max_consecutive_ones(numbers = [1, 0, 1, 1, 0, 1]))
# print(max_consecutive_ones())