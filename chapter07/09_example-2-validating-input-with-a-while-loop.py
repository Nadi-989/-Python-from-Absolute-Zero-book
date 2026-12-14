"""Chapter 7: Loops — Making the Computer Do the Boring Part
Example 2: Validating Input with a while Loop

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

grade = int(input("Grade (0-100): "))
while grade < 0 or grade > 100:
    print("  Out of range!")
    grade = int(input("Grade (0-100): "))

print(f"Recorded: {grade}")
