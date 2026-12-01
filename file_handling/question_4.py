# File Handling — w+, r+, and a+

# These modes combine reading and writing.
# Mode	Meaning
# r+	Read and write; file must exist
# w+	Read and write; overwrites existing content
# a+	Read and append; creates file if missing


# with open("sample.txt", "r+") as file:
#     print(file.read())
#     file.write("python")


# r+ does not automatically move the pointer to the beginning before writing.
# file.seek(0) moves it to the beginning.
# w+ truncates the existing file when opened.

with open("sample.txt", "r+") as file:
    file.seek(0)   #brings pointer to the beginning.
    file.write("Java")



