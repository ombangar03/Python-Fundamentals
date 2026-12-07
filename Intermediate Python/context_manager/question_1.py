# What is a context manager?
# A context manager helps you manage something before and after you use it.

file = open("data.txt", "w")
file.write("Hello Python")
file.close()


# Here:
# - open() opens the file.
# - write() writes data.
# - close() closes the file.

with open("data.txt", "w") as file:
    # file is a variable that refers to the opened file.
    file.write("Hello Python!")

# That's it!

# Python automatically closes the file when the with block finishes,
#  even if an error occurs inside it.

"""Your first exercise
Write a program that:
1. Opens a file named practice.txt using with.
2. Writes "I am learning context managers" into it.
3. Opens the same file again using with.
4. Reads the content and prints it."""

with open("practice.txt", "w") as file:
    file.write("I am learning context managers.")

with open("practice.txt", "r") as file:
    content = file.read()
    print(content)