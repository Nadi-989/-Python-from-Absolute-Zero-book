"""Appendix A: Solutions to the Exercises
12.9.1 Safe divide

Example from "Python from Absolute Zero".
"""

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 4))
print(safe_divide(10, 0))
