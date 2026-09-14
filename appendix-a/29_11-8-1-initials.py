"""Appendix A: Solutions to the Exercises
11.8.1 Initials

Example from "Python from Absolute Zero".
"""

def clean_name(raw):
    words = raw.strip().split()
    if not words:
        return "", ""          # graceful on empty input
    fixed = [w.capitalize() for w in words]
    full = " ".join(fixed)
    initials = ".".join(w[0] for w in fixed) + "."
    return full, initials

print(clean_name("  ali  HASSAN kareem "))
print(clean_name("   "))
