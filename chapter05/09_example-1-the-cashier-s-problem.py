"""Chapter 5: Operators — The Verbs of Programming
Example 1: The Cashier's Problem

Example from "Python from Absolute Zero".
"""

change = 8750

notes_5000 = change // 5000
change = change % 5000
notes_1000 = change // 1000
change = change % 1000
notes_250 = change // 250

print(f"5000s: {notes_5000}, 1000s: {notes_1000}, 250s: {notes_250}")
