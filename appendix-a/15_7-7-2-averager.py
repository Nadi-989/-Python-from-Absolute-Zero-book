"""Appendix A: Solutions to the Exercises
7.7.2 Averager

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

total = 0
count = 0

while True:
    entry = input("Number (or 'done'): ")
    if entry == "done":
        break
    total += float(entry)
    count += 1

if count:
    print(f"{count} numbers, average {total / count:.2f}")
else:
    print("No numbers entered.")
