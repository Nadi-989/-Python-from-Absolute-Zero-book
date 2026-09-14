"""Appendix A: Solutions to the Exercises
15.7.3 Shapes family

Example from "Python from Absolute Zero".
"""

class Shape:
    def area(self):
        return 0

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

for shape in [Circle(2), Square(3), Circle(1)]:
    print(shape.describe())
