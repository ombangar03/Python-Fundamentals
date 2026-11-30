"""Polymorphism
Create two classes:

Dog

- Method sound() prints "Dog barks".

Cat

- Method sound() prints "Cat meows".

Requirements:
1. Create one object of each class.
2. Store both objects in a single list.
3. Use one for loop to call sound() on both objects."""


class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

animal_sound = [dog, cat]

for animal in animal_sound:
    animal.sound()