"""Chapter 9: Lists — One Name, Many Values
Example 2: Removing Duplicates, Order Preserved

Example from "Python from Absolute Zero".
"""

visitors = ["ali", "sara", "ali", "omar", "sara", "ali", "lina"]

unique = []
for name in visitors:
    if name not in unique:
        unique.append(name)

print(unique)
print(f"{len(visitors)} visits by {len(unique)} distinct people")
