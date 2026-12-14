# Find the longest word in a sentence
# Given a sentence, return the longest word.

def longest_word(sentence: str) -> str:
    length = ""

    for word in sentence.split():
        if len(word) > len(length):
            length = word

    return length    


sentence = "Python programming is very interesting"
print(longest_word(sentence))