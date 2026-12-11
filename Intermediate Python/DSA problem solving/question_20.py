# Move all negative numbers to the beginning
# Given a list of positive and negative integers, move all negative numbers to the beginning 
# while preserving the relative order of both groups.

def move_negatives(numbers: list[int]) -> list[int]:
    
    negative = []
    positive = []
    zeros = []

    for num in numbers:
        if num < 0:
            # print(num)
            negative.append(num)
        elif num > 0:
            positive.append(num)
        else:
            zeros.append(num)

    return negative + zeros + positive 

    


numbers = [1, -2, 0, -4, 5, 0]
print(move_negatives(numbers))