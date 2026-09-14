"""Chapter 11: Strings in Depth — The Craft of Text
11.1 Strings Are Sequences (So You Already Know Half)

Example from "Python from Absolute Zero".
"""

word = "Python"
print(word[0], word[-1])     # P n
print(word[0:3])             # Pyt
print(word[::-1])            # nohtyP
print(len(word))             # 6
print("th" in word)          # True

for letter in "abc":
    print(letter.upper(), end=" ")
