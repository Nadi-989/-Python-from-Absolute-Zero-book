"""Appendix A: Solutions to the Exercises
13.8.2 File statistics

Example from "Python from Absolute Zero".
"""

filename = "diary.txt"

try:
    with open(filename, encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print("No such file.")
else:
    lines = text.splitlines()
    words = text.split()
    print(f"{len(lines)} lines, {len(words)} words, {len(text)} chars")
