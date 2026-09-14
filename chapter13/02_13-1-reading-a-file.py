"""Chapter 13: Files — Programs That Remember
13.1 Reading a File

Example from "Python from Absolute Zero".
"""

with open("quotes.txt") as f:      # "r" is the default mode
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
