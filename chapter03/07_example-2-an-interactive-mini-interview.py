"""Chapter 3: First Programs — Output, Input, and the Rules of the Road
Example 2: An Interactive Mini-Interview

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

print("-- Quick interview --")
name = input("Name? ")
city = input("City? ")
hobby = input("Favorite hobby? ")

print()   # an empty print = one blank line
print("Summary:", name, "from", city, "who loves", hobby)
