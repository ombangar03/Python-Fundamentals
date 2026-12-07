# Find the first non-repeating character

text = "swiss"

def first_non_repeating(text: str) -> str | None:
    # your logic
    count = {}
    for char in text:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1

    # return count 
    # counter = 0
    for key, value in count.items():
        if value == 1:
            # print(key)
            return key
            # break
    return None
print(first_non_repeating(text))
# print(first_non_repeating("swiss"))  # w
# print(first_non_repeating("aabb"))   # None
# print(first_non_repeating("aabbc"))  # c
# print(first_non_repeating("")) 
