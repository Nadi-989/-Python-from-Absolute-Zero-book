"""Chapter 8: Functions — Building Your Own Commands
8.4 Default Values

Example from "Python from Absolute Zero".
"""

def power(base, exponent=2):
    return base ** exponent

print(power(6))        # exponent omitted -> uses default 2 -> 36
print(power(2, 10))    # default overridden -> 1024
