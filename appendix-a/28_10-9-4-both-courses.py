"""Appendix A: Solutions to the Exercises
10.9.4 Both courses

Example from "Python from Absolute Zero".
"""

python_course = ["ali", "sara", "omar", "lina"]
math_course = ["sara", "hadi", "omar"]

p = set(python_course)
m = set(math_course)

print("Both courses:", p & m)
print("Python only:", p - m)
print("Distinct students:", len(p | m))
