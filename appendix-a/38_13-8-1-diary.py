"""Appendix A: Solutions to the Exercises
13.8.1 Diary

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

from datetime import date

entry = input("Today's note: ").strip()
if entry:
    with open("diary.txt", "a", encoding="utf-8") as f:
        f.write(f"[{date.today()}] {entry}\n")
    print("Saved.")
