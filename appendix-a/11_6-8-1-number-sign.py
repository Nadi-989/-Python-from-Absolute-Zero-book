"""Appendix A: Solutions to the Exercises
6.8.1 Number sign

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

n = float(input("A number: "))

if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
