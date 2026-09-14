"""Appendix A: Solutions to the Exercises
15.7.1 Rectangle

Example from "Python from Absolute Zero".
"""

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def __str__(self):
        return f"Rectangle {self.width}x{self.height}"

r = Rectangle(3, 5)
print(r, "| area", r.area(), "| square?", r.is_square())
