"""Chapter 7: Loops — Making the Computer Do the Boring Part
7.5 Nested Loops

Example from "Python from Absolute Zero".
"""

for row in range(1, 4):
    for col in range(1, 5):
        print(f"{row * col:3}", end=" ")
    print()
