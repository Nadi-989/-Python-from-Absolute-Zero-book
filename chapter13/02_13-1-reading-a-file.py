"""Chapter 13: Files — Programs That Remember
13.1 Reading a File

Example from "Python from Absolute Zero".
"""

# "r" is the default mode
with open("quotes.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
