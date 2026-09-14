"""Chapter 16: Pythonic Code — Writing Like a Native
16.1 List Comprehensions

Example from "Python from Absolute Zero".
"""

words = ["python", "is", "fun"]
lengths = {w: len(w) for w in words}
print(lengths)
