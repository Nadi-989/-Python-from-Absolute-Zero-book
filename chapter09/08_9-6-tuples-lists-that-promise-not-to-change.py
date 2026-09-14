"""Chapter 9: Lists — One Name, Many Values
9.6 Tuples: Lists That Promise Not to Change

Example from "Python from Absolute Zero".
"""

x, y = (3, 5)
print(f"x={x}, y={y}")

a, b = 10, 20      # tuple parentheses are often optional
a, b = b, a        # the famous one-line swap!
print(a, b)
