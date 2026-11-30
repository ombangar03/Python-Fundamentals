"""Create the Student class with:
- name, roll_number, marks
- Class variable school_name
- Instance method display_details()
- Class method change_school_name()
Create two objects and change the school name to "XYZ School"."""


class Student:
    school_name = "SBOA Public School"
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_details(self):
        print("School Name:", self.school_name)
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)

    @classmethod
    def change_school_name(cls, new_school_name):
        cls.school_name = new_school_name


std = Student("Rahul", 34, 87)
std2 = Student("Om", 65, 82)

std.display_details()

std.change_school_name("SFS High School")
print("New School Name:", std.school_name)
std2.display_details()

    