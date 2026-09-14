"""Appendix A: Solutions to the Exercises
8.8.2 max_of_three

Example from "Python from Absolute Zero".
"""

def max_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest

print(max_of_three(3, 17, 9))
