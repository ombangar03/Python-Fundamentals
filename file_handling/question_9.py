# csv.DictReader()

# instead of accessing columns through indexes, you can access them
# by column names

import csv

with open("employee.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # print(row["name"])
        # print(row["salary"])
        print(row["age"])


# csv.reader()	                                  csv.DictReader()
# Returns each row as a list	                      Returns each row as a dictionary
# Access using row[0]	                             Access using row["name"]
# Header is included as the first row	             Header is used as dictionary keys