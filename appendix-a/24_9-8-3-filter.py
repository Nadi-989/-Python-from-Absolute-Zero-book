"""Appendix A: Solutions to the Exercises
9.8.3 Filter

Example from "Python from Absolute Zero".
"""

numbers = [3, -1, 8, -7, 0, 12]

positives = []
for n in numbers:
    if n > 0:
        positives.append(n)
print(positives)

# Chapter 16 compresses this to one line:
# positives = [n for n in numbers if n > 0]
