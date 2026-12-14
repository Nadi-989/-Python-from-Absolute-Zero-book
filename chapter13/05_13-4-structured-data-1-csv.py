"""Chapter 13: Files — Programs That Remember
13.4 Structured Data 1: CSV

Example from "Python from Absolute Zero".
"""

import csv

rows = [
    ["name", "subject", "score"],
    ["Ali", "Math", 90],
    ["Sara", "Physics", 95],
    ["Omar", "Math", 78],
]

with open("grades.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open("grades.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)
