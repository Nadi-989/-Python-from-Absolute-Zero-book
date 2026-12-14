"""Appendix A: Solutions to the Exercises
6.8.3 BMI classifier

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = weight / height ** 2

if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"

print(f"BMI {bmi:.1f} -> {category}")
