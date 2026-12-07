# Next: Optional values with None
# A function sometimes returns a value, 
# but sometimes has nothing meaningful to return.

def find_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Om"
    return None

"""str | None means the function may return either:
- A string, such as "Om"
- None, meaning no value was found"""

# Exercise: Write a function find_even_number that accepts a list of integers 
# and returns the first even number. 
# If there is no even number, return None.

def find_even_numbers(num: list[int]) -> int | None:
    for i in num:
        if i % 2 == 0:
            return i
    return None


print(find_even_numbers([1, 3, 5, 6, 8, 10]))
print(find_even_numbers([1, 3, 5, 7]))
    
# Function	                                  Return type
# Return all even numbers	                        list[int]
# Return the first even number	                    int
# Return the first even number or                    nothing	int \| None
