# Inheritance and Method Overriding

"""Create these two classes:

Parent class: Vehicle
- Constructor with brand and model.
- Method start() prints "Vehicle is starting".
Child class: Car
- Inherits from Vehicle.
- Adds a fuel_type attribute.
- Overrides start() to print "Car is starting"."""

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):

    def __init__(self, brand, model, fule_type):
        super().__init__(brand, model)
        self.fule_type = fule_type
    
    def start(self):
        print("Car is starting")
        

car = Car("Toyota", "Fortuner", "Diesel")

print("Brand:", car.brand)
print("Model:", car.model)
print("Fule:", car.fule_type)
car.start()
