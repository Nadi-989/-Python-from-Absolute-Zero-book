"""Chapter 10: Dictionaries — Data with Labels
10.4 Looping Over Dictionaries

Example from "Python from Absolute Zero".
"""

grades = {"math": 90, "physics": 85, "english": 92}

for subject in grades:                    # plain loop -> keys
    print(subject, end=" ")
print()

for subject, score in grades.items():     # .items() -> key AND value
    print(f"{subject:<10} {score}")
