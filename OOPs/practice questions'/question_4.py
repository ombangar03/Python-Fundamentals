# Create an abstract class called Shape.

# Requirements:
# 1. Import ABC and abstractmethod.
# 2. Create an abstract method called area().
# 3. Create a child class Rectangle.
# 4. Implement area() inside Rectangle.
# 5. Accept length and width through the constructor.
# 6. Create an object and calculate its area.


from abc import ABC, abstractmethod

class Shape(ABC):
    
    @abstractmethod  
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width  

    def area(self):
        return self.length * self.width


calculate = Rectangle(10, 5)

print("Rectangle Area:", calculate.area())

# One important interview point: You cannot create a Shape() object 
# directly because it contains an abstract method that hasn't been implemented.