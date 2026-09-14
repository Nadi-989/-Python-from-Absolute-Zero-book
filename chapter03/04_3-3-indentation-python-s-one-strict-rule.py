"""Chapter 3: First Programs — Output, Input, and the Rules of the Road
3.3 Indentation: Python's One Strict Rule

Example from "Python from Absolute Zero".
"""

age = 20
if age >= 18:
    print("You are an adult")      # indented: belongs to the if
    print("You can vote")          # indented: also belongs to the if
print("This prints no matter what") # not indented: outside the if
