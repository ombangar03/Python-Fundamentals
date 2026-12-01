# next concept: read(), readline() and readlines()
# different ways to read file content

with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())