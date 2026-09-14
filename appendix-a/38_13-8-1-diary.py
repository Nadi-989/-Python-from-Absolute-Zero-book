"""Appendix A: Solutions to the Exercises
13.8.1 Diary

Example from "Python from Absolute Zero".
"""

from datetime import date

entry = input("Today's note: ").strip()
if entry:
    with open("diary.txt", "a") as f:
        f.write(f"[{date.today()}] {entry}\n")
    print("Saved.")
