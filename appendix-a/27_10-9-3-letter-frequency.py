"""Appendix A: Solutions to the Exercises
10.9.3 Letter frequency

Example from "Python from Absolute Zero".
"""

word = "programming"

counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

print(counts)
print("Winner:", max(counts, key=counts.get))
