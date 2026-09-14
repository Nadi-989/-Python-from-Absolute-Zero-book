"""Appendix A: Solutions to the Exercises
10.9.2 Grade average

Example from "Python from Absolute Zero".
"""

grades = {"math": 90, "physics": 85, "english": 92}

total = 0
for score in grades.values():
    total += score

print(f"Average: {total / len(grades):.1f}")
