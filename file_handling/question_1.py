# File handling allows Python to interact with files stored on your computer.
# For example:
# - Create a text file.
# - Write data into a file.
# - Read existing data.
# - Append new data without deleting existing content.
# - Delete or rename files.

#opening a file - open()- python built-in open()function

# file = open("sample.txt", "r")

# content = file.read()

# print(content)
# file.close()

"""
it accepts two important arguments.
file_name "sample.txt"
mode: "r" (read mode)

Common file modes
Mode	Purpose
r	    Read an existing file
w	    Write; creates or overwrites a file
a	    Append data to the end
x	    Create a new file; fails if it exists
r+	    Read and write

"""


# with open("sample.txt", "w") as file:
#     file.write("Hello Python")

# with open("sample.txt", "r") as file:
#     content = file.read()
#     print(content)

# append 

with open("sample.txt", "a") as file:
    file.write("\nBanana")

with open("sample.txt", "r") as file:
    # content = file.read()
    print(file.read())


