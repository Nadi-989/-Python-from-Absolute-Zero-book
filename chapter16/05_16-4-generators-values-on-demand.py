"""Chapter 16: Pythonic Code — Writing Like a Native
16.4 Generators: Values on Demand

Example from "Python from Absolute Zero".
"""

def countdown(n):
    print("(starting)")
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x)

total = sum(n * n for n in range(1, 1_000_001))   # generator expression
print(f"Sum of a million squares: {total}")
