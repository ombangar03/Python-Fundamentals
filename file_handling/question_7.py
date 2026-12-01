# os module
# helps us to manage files and directories

# Method	               Purpose
# os.remove()	            Delete a file
# os.rename()	             Rename a file
# os.path.exists()	            Check whether a file exists
# os.mkdir()	                  Create a directory
# os.listdir()	                   List directory contents


import os

# if os.path.exists("sample.txt"):
#     print("file exists")

# else:
#     print("file does not exist")



# os.remove("sample.txt")
# print("file deleted")


if os.path.exists("sample.txt"):
    os.remove("sample.txt")
    print("file deleted")

else:
    print("file does not exist")