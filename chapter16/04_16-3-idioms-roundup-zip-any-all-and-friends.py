"""Chapter 16: Pythonic Code — Writing Like a Native
16.3 Idioms Roundup: zip, any, all, and Friends

Example from "Python from Absolute Zero".
"""

names = ["Ali", "Sara", "Omar"]
scores = [85, 95, 78]

for name, score in zip(names, scores):     # walk two lists in step
    print(f"{name}: {score}")

print(any(s >= 90 for s in scores))        # does ANYONE have 90+?
print(all(s >= 60 for s in scores))        # did EVERYONE pass?
print(max(zip(scores, names)))             # top scorer, one line
