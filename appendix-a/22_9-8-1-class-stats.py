"""Appendix A: Solutions to the Exercises
9.8.1 Class stats

Example from "Python from Absolute Zero".
"""

scores = [72, 85, 91, 60, 78]
average = sum(scores) / len(scores)

above = 0
for s in scores:
    if s > average:
        above += 1

print(f"Average: {average:.1f}")
print(f"Highest: {max(scores)}, Lowest: {min(scores)}")
print(f"{above} scored above average")
