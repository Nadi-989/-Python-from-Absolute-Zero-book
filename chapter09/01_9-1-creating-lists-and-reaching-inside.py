"""Chapter 9: Lists — One Name, Many Values
9.1 Creating Lists and Reaching Inside

Example from "Python from Absolute Zero".
"""

scores = [85, 92, 78, 95, 88]
names = ["Ali", "Sara", "Omar"]
mixed = [1, "two", 3.0, True]      # types can mix freely
empty = []                          # an empty list, ready to grow

print(scores[0])     # 85
print(scores[2])     # 78
print(scores[-1])    # 88
print(len(scores))   # 5
