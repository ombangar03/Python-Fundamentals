names = ["om", "rahul", "amit", "sneha", "rohan"]

#extract names: 
extract_names = [name.upper() for name in names if len(name) > 4]
print(extract_names)



# Conditional transformation
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_odd = [("even" if num % 2 == 0 else "odd") for num in numbers]
print(even_odd)