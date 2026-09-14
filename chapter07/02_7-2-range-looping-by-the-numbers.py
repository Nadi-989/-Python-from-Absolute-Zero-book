"""Chapter 7: Loops — Making the Computer Do the Boring Part
7.2 range(): Looping by the Numbers

Example from "Python from Absolute Zero".
"""

for i in range(5):          # 0, 1, 2, 3, 4      (start at 0, stop BEFORE 5)
    print(i, end=" ")
print()

for i in range(1, 6):       # 1, 2, 3, 4, 5      (start, stop)
    print(i, end=" ")
print()

for i in range(10, 0, -2):  # 10, 8, 6, 4, 2     (start, stop, step)
    print(i, end=" ")
