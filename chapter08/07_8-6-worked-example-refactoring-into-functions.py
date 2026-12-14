"""Chapter 8: Functions — Building Your Own Commands
8.6 Worked Example: Refactoring into Functions

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

# AFTER: three small tools + one coordinator
def read_positive(prompt):
    """Read a number, insisting it be positive."""
    value = float(input(prompt))
    while value <= 0:
        value = float(input("Must be positive. Try again: "))
    return value

def compute_bmi(weight, height):
    return weight / height ** 2

def classify(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    return "overweight"

def main():
    weight = read_positive("Weight (kg): ")
    height = read_positive("Height (m): ")
    bmi = compute_bmi(weight, height)
    print(f"BMI = {bmi:.1f} -> {classify(bmi)}")

main()
