"""Chapter 10: Dictionaries — Data with Labels
Example 2: Grouping — Flipping a Dict Inside Out

Example from "Python from Absolute Zero".
"""

grades = {"ali": "B", "sara": "A", "omar": "B", "lina": "A", "hadi": "C"}

by_grade = {}
for student, grade in grades.items():
    if grade not in by_grade:
        by_grade[grade] = []          # first member founds the group
    by_grade[grade].append(student)

for grade in sorted(by_grade):
    print(f"{grade}: {by_grade[grade]}")
