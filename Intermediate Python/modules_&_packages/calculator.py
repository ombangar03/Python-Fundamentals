def add(a, b):
    return a + b

if __name__ == "__main__":     #Run this code only if this file is being executed directly
    print("Calculator module loaded.")

# What does __name__ mean?
# Python automatically creates a 
# special variable called __name__ in every Python file.

# How the file is used	                    Value of __name__
# Run directly	                               "__main__"
# Imported as a module	                       Module's name, e.g. "calculator"