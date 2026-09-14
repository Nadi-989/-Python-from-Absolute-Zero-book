"""Chapter 10: Dictionaries — Data with Labels
10.5 A Dictionary as an Accumulator: Counting Things

Example from "Python from Absolute Zero".
"""

text = "the quick brown fox jumps over the lazy dog the end"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1

print(counts)
