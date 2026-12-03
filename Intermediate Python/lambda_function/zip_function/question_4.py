names = ["Om", "Rahul", "Amit", "Pranav"]
marks = [85, 45, 72, 90]

# Use zip() and filter() with a lambda to select students whose marks
#  are greater than or equal to 70

result = list(filter(lambda student: student[1] >= 70, zip(names, marks)))
print(result)