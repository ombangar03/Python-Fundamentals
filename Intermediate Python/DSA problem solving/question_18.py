# Check whether two strings are anagrams
# Two strings are anagrams if they contain the same characters 
# with the same frequency, but possibly in a different order.



def are_anagrams(text_1: str, text_2: str) -> bool:
    if len(text_1) != len(text_2):
        return False

    char_count = {}

    for char in text_1:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    # return True

    for char in text_2:
        if char not in char_count or char_count[char] == 0:
            return False
        
        char_count[char] -= 1

    return True


# text_1 = "listen"
# text_2 = "silent"

# result = are_anagrams(text_1, text_2)
# print(result)

print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("hello", "world"))    # False
print(are_anagrams("aab", "abb"))        # False
print(are_anagrams("aab", "baa")) 