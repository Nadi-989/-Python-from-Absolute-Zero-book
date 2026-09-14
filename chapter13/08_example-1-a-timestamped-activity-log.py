"""Chapter 13: Files — Programs That Remember
Example 1: A Timestamped Activity Log

Example from "Python from Absolute Zero".
"""

from datetime import datetime

def log(message):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("activity.log", "a") as f:
        f.write(f"[{stamp}] {message}\n")

log("Program started")
log("Processed 42 records")
log("Program finished cleanly")

with open("activity.log") as f:
    print(f.read().strip())
