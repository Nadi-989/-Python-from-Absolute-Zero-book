"""Chapter 11: Strings in Depth — The Craft of Text
11.6 Worked Example: A Name Formatter

Example from "Python from Absolute Zero".
"""

def clean_name(raw):
    """Normalize a messy full name and produce initials."""
    words = raw.strip().split()
    fixed = []
    for w in words:
        fixed.append(w.capitalize())
    full = " ".join(fixed)
    initials = ".".join(w[0] for w in fixed) + "."
    return full, initials

name, initials = clean_name("  ali  HASSAN kareem ")
print(name)
print(initials)
