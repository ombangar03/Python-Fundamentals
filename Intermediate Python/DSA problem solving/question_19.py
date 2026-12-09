# Find the first repeated character
# Given a string, return the first character that appears more than once,
#  based on the order in which you scan the string.


def first_repeated_char(text: str) -> str | None:
    
    # count = {}
    seen = set()
    # return count

    for char in text:
        if char in seen:
            # print(char)
            return char
            # break
        else:
            seen.add(char)
    
    return None


text = "abcaed"
result = first_repeated_char(text)
print(result)