"""Chapter 4: Variables and Data Types — Teaching Programs to Remember
4.5 Type Conversion — and the input() Trap

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (TypeError) — the book uses it to show
what the error looks like and how to read the traceback.

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

age = input("How old are you? ")
print(age + 1)
