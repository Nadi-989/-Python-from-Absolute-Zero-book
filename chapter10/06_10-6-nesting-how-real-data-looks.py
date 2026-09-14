"""Chapter 10: Dictionaries — Data with Labels
10.6 Nesting: How Real Data Looks

Example from "Python from Absolute Zero".
"""

team = [
    {"name": "Ali",  "skills": ["Python", "SQL"]},
    {"name": "Sara", "skills": ["Python", "Django", "Git"]},
    {"name": "Omar", "skills": ["Excel"]},
]

for member in team:
    n = len(member["skills"])
    label = "skill" if n == 1 else "skills"
    print(f"{member['name']}: {n} {label}")

print(team[1]["skills"][0])    # drilling in, layer by layer
