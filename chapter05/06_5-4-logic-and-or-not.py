"""Chapter 5: Operators — The Verbs of Programming
5.4 Logic: and, or, not

Example from "Python from Absolute Zero".
"""

height = 145
has_ticket = True

print(height >= 140 and has_ticket)    # True: BOTH conditions hold
print(height >= 160 or has_ticket)     # True: at least one holds
print(not has_ticket)                  # False: not flips the value
