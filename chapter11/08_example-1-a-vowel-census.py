"""Chapter 11: Strings in Depth — The Craft of Text
Example 1: A Vowel Census

Example from "Python from Absolute Zero".
"""

def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

for word in ["Python", "Mesopotamia", "rhythm"]:
    print(f"{word:<12} -> {count_vowels(word)} vowels")
