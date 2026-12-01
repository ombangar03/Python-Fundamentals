# file pointer - tell() and seek()

# tell() tells you the current file position.
# seek() moves the file pointer to a specified position.

with open("sample.txt", "r") as file:
    print(file.read(4))
    print(file.tell())
    file.seek(0)
    print(file.read(2))