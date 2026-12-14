"""Chapter 16: Pythonic Code — Writing Like a Native
Example 1: A Data-Cleaning Pipeline in Comprehensions

Example from "Python from Absolute Zero".
"""

raw = [" baghdad", "BASRA", "baghdad ", "Erbil", "", "basra", " ", "Mosul"]

cleaned = [c.strip().title() for c in raw if c.strip()]
unique_sorted = sorted(set(cleaned))
counts = {city: cleaned.count(city) for city in unique_sorted}

print(cleaned)
print(counts)
