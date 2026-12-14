"""Appendix A: Solutions to the Exercises
13.8.3 CSV averages

Example from "Python from Absolute Zero".
"""

import csv

scores = []
with open("grades.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)                      # skip the header row
    for name, subject, score in reader:
        score = int(score)            # CSV gives text - convert it
        scores.append(score)
        print(f"{name:<8} {score}")

print(f"Class average: {sum(scores) / len(scores):.1f}")
