"""Chapter 6: Making Decisions with if
6.6 Worked Example: A Small Triage Program

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

print("=== Ticket Price Calculator ===")
age = int(input("Age: "))
is_student = input("Student? (yes/no): ") == "yes"

if age < 5:
    price = 0
elif age < 18 or is_student:
    price = 5
elif age >= 65:
    price = 7
else:
    price = 12

print(f"Your ticket: ${price}")
