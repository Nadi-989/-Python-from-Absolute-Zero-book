"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.4 Catch Specifically, Not Greedily

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

try:
    a = int(input("Numerator: "))
    b = int(input("Denominator: "))
    print(f"Result: {a / b}")
except ValueError:
    print("Both inputs must be whole numbers.")
except ZeroDivisionError:
    print("Division by zero is not allowed.")
