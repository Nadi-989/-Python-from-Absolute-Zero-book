"""Appendix A: Solutions to the Exercises
5.7.4 Leap year

Example from "Python from Absolute Zero".
"""

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

for y in [2024, 1900, 2000, 2026]:
    print(y, is_leap(y))
