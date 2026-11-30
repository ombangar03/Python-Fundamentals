# Classes, Objects & Encapsulation
# Requirements:
# 1. Create a class called Employee.
# 2. Initialize name, employee_id, and salary.
# 3. Make salary a private variable.
# 4. Create a method get_salary() to return the salary.
# 5. Create a method increase_salary(amount) to increase the salary.
# 6. Create an object and increase its salary by ₹5,000.


class Employee:
    def __init__(self, name, empoloyee_id, salary):
        self.name = name
        self.employee_id  = empoloyee_id
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def increase_salary(self, amount):
        if amount > 0:
            self.__salary += amount
        else:
            print("Invalid incerement amount")

emp = Employee("Om", 101, 35000)
print("Employee Name:", emp.name)
print("Employee ID:", emp.employee_id)
print("Employee Salary:", emp.get_salary())

emp.increase_salary(5000)
print("Updated salary:", emp.get_salary())