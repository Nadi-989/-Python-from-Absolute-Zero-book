"""Chapter 5: Operators — The Verbs of Programming
5.5 Precedence: Who Goes First?

Example from "Python from Absolute Zero".
"""

# Legal but requires thought:
result = 2 + 3 * 4 ** 2 > 40 and True

# Same logic, zero thought required:
result = ((2 + 3 * (4 ** 2)) > 40) and True
print(result)
