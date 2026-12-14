"""Chapter 6: Making Decisions with if
6.5 Truthiness: Python's Generous Idea of True

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

name = input("Your name: ")

if name:                      # instead of: if name != ""
    print(f"Welcome, {name}!")
else:
    print("You did not type anything.")
