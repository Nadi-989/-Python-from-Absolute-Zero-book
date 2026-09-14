"""Chapter 14: Modules and pip — Standing on Shoulders
14.2 A Guided Tour of the Standard Library

Example from "Python from Absolute Zero".
"""

from collections import Counter

words = "the cat and the dog and the bird".split()
counts = Counter(words)
print(counts)
print(counts.most_common(2))
