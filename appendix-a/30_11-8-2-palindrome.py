"""Appendix A: Solutions to the Exercises
11.8.2 Palindrome

Example from "Python from Absolute Zero".
"""

def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

for word in ["Madam", "Python", "never odd or even"]:
    print(f"{word}: {is_palindrome(word)}")
