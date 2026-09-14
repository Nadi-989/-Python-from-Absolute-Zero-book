"""Chapter 15: Object-Oriented Programming — Modeling the World
15.1 Your First Class

Example from "Python from Absolute Zero".
"""

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says: Woof!")

    def human_years(self):
        return self.age * 7

rex = Dog("Rex", 3)
luna = Dog("Luna", 5)

rex.bark()
luna.bark()
print(f"Luna is {luna.human_years()} in human years")
