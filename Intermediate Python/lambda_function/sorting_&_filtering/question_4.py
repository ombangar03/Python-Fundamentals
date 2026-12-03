# Sort using a lambda

students = [
    ("Om", 75),
    ("Rahul", 90),
    ("Amit", 60),
    ("Sneha", 85)
]

# Your task is to sort the students by their marks in ascending order using:sorted()
# The sorted() function accepts a key parameter,
#  which tells Python what value to use for sorting.

sorted_student = sorted(students, key=lambda student: student[1]) #reverse=True)": for descending"
print(sorted_student)

