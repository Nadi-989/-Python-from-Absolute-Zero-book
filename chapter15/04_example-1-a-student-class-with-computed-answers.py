"""Chapter 15: Object-Oriented Programming — Modeling the World
Example 1: A Student Class with Computed Answers

Example from "Python from Absolute Zero".
"""

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if not 0 <= grade <= 100:
            raise ValueError(f"Grade out of range: {grade}")
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        n = len(self.grades)
        return f"{self.name}: avg {self.average():.1f} from {n} grades"

sara = Student("Sara")
for g in [88, 95, 79]:
    sara.add_grade(g)
print(sara)
