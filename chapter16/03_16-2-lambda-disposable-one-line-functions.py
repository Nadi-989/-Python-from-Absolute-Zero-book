"""Chapter 16: Pythonic Code — Writing Like a Native
16.2 lambda: Disposable One-Line Functions

Example from "Python from Absolute Zero".
"""

students = [("Ali", 85), ("Sara", 95), ("Omar", 78)]

by_score = sorted(students, key=lambda s: s[1], reverse=True)
print(by_score)

words = ["banana", "fig", "cherry"]
print(sorted(words, key=len))          # a built-in works as a key too
