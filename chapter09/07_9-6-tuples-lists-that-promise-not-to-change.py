"""Chapter 9: Lists — One Name, Many Values
9.6 Tuples: Lists That Promise Not to Change

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (TypeError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

point = (3, 5)
print(point[0])          # indexing and slicing work exactly like lists

point[0] = 99
