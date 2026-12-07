# Type hints with collections
# Now let's learn how to add type hints to lists.

# Your next exercise:

# Write a function called get_even_numbers that:
# - Accepts a list of integers.
# - Returns a list of integers containing only the even numbers.
# - Uses type hints for both the parameter and return value.
def get_even_numbers(num: list[int]) -> list[int]:
    # list[int] means the function is expected to return a list of integers.

#     even_num = []
#     for i in range(len(num)):
#         if num[i] % 2 == 0:
#             even_num.append(num[i])
#     return even_num

# numbers = get_even_numbers([1,2,3,4,5,6])
# print(numbers)

    return [n for n in num if n % 2 == 0]

num = get_even_numbers([1,2,3,4,5,6])
print(num)
    