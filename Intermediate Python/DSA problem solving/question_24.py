# Check if a string is a palindrome

def is_palindrome(text: str) -> bool:
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1
    
    return True


text = "madam"

print(is_palindrome(text))
print(is_palindrome(text = "python"))