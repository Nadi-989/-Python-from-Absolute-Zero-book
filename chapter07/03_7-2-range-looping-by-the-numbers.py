"""Chapter 7: Loops — Making the Computer Do the Boring Part
7.2 range(): Looping by the Numbers

Example from "Python from Absolute Zero".
"""

total = 0
for n in range(1, 101):
    total += n
print(f"1 + 2 + ... + 100 = {total}")
