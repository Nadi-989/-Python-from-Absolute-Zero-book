"""Chapter 11: Strings in Depth — The Craft of Text
11.3 split() and join(): Text to List and Back

Example from "Python from Absolute Zero".
"""

line = "Ali,25,Baghdad,Engineer"
fields = line.split(",")
print(fields)
print(f"Name: {fields[0]}, Job: {fields[3]}")

words = "the quick brown fox".split()    # no argument: split on spaces
print(words)

print(" -> ".join(["home", "about", "contact"]))
print("".join(["a", "b", "c"]))
