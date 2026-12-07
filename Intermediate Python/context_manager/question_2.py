# try vs with
# we can use try/finally to close a file.

file = open("practice.txt", "w")
try:
    file.write("Learning python")
finally:
    file.close() #This also ensures the file closes, even if an error occurs.
    