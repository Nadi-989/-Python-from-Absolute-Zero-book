"""Chapter 16: Pythonic Code — Writing Like a Native
16.1 List Comprehensions

Example from "Python from Absolute Zero".
"""

# The loop you know:
squares = []
for n in range(1, 6):
    squares.append(n * n)

# The comprehension — identical result:
squares = [n * n for n in range(1, 6)]
print(squares)

# With a filter clause:
evens = [n for n in range(20) if n % 2 == 0]
print(evens)

# Transforming data:
names = ["  ali ", "SARA", " omar"]
clean = [name.strip().title() for name in names]
print(clean)
