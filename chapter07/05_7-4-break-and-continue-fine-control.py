"""Chapter 7: Loops — Making the Computer Do the Boring Part
7.4 break and continue: Fine Control

Example from "Python from Absolute Zero".
"""

# break: leave the loop immediately
for n in range(1, 100):
    if n * n > 200:
        print(f"First number whose square exceeds 200: {n}")
        break

# continue: skip the rest of THIS iteration only
for n in range(1, 8):
    if n % 2 == 0:
        continue          # even? skip the print, jump to next n
    print(n, end=" ")
