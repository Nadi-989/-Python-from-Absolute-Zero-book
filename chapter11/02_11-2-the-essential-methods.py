"""Chapter 11: Strings in Depth — The Craft of Text
11.2 The Essential Methods

Example from "Python from Absolute Zero".
"""

raw = "   Hello, Python World!   "

print(raw.strip())            # trim surrounding whitespace
print(raw.lower())            # -> lowercase copy
print(raw.upper())            # -> UPPERCASE COPY
print(raw.replace("o", "0"))  # replace ALL occurrences
print(raw.count("o"))         # 3
print(raw.find("Python"))     # 9 (start index; -1 if absent)
print("report.pdf".endswith(".pdf"))     # True
print("data2026".startswith("data"))     # True
print("42".isdigit())                    # True - great for validating input
