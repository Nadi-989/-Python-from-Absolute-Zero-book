"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.7 The Pattern You Will Use Forever: Ask Until Valid

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

def ask_int(prompt):
    """Keep asking until the user enters a valid whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Not a valid number - try again.")

age = ask_int("Age: ")
print(f"Recorded: {age}")
