"""Chapter 13: Files — Programs That Remember
13.1 Reading a File

Example from "Python from Absolute Zero".
"""

with open("quotes.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(content)
print(f"Total characters: {len(content)}")
