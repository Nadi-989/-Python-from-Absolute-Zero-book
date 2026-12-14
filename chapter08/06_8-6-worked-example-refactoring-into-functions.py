"""Chapter 8: Functions — Building Your Own Commands
8.6 Worked Example: Refactoring into Functions

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

# BEFORE: one tangled script
w = float(input("Weight (kg): "))
h = float(input("Height (m): "))
bmi = w / h ** 2
if bmi < 18.5:
    print("underweight")
elif bmi < 25:
    print("normal")
else:
    print("overweight")
