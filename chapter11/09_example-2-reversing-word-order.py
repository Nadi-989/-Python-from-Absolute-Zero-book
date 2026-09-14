"""Chapter 11: Strings in Depth — The Craft of Text
Example 2: Reversing Word Order

Example from "Python from Absolute Zero".
"""

def reverse_words(sentence):
    words = sentence.split()
    reversed_list = words[::-1]
    return " ".join(reversed_list)

print(reverse_words("keep it simple"))
print(reverse_words("first solve the problem then write the code"))

# The whole pipeline as one chain, once you trust each step:
print(" ".join("keep it simple".split()[::-1]))
