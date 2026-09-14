"""Chapter 15: Object-Oriented Programming — Modeling the World
15.4 Inheritance: Building on Existing Classes

Example from "Python from Absolute Zero".
"""

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Cat(Animal):                    # Cat inherits from Animal
    def speak(self):                  # ...and overrides speak
        print(f"{self.name} says: Meow!")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says: Woof!")

class Fish(Animal):
    pass                              # inherits everything, changes nothing

animals = [Cat("Whiskers"), Dog("Rex"), Fish("Bubbles")]
for a in animals:
    a.speak()
