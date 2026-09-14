"""Appendix A: Solutions to the Exercises
16.8.1 Translate

Example from "Python from Absolute Zero".
"""

odd_squares = [n * n for n in range(1, 20) if n % 2 == 1]

sentence = "python makes hard things easy"
lengths = [len(word) for word in sentence.split()]

names = ["ali", "sara", "amal", "omar"]
a_names = [n.upper() for n in names if n.startswith("a")]

print(odd_squares)
print(lengths)
print(a_names)
