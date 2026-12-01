# flush(), close()
# Two useful file operations:
# - close() closes the file.
# - flush() forces buffered data to be written to the underlying file without closing it.

file = open("sample.txt", "w")
file.write("hello python")

file.flush()

print(file.closed)  # file is not close

file.close()

print(file.closed)