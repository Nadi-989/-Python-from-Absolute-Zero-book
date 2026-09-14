"""Chapter 7: Loops — Making the Computer Do the Boring Part
Example 1: A Star Pyramid

Example from "Python from Absolute Zero".
"""

height = 4
for row in range(1, height + 1):
    spaces = " " * (height - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)
