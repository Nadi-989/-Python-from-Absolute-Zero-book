"""Chapter 13: Files — Programs That Remember
13.2 Writing Files

Example from "Python from Absolute Zero".
"""

lines = ["Buy groceries", "Call the dentist", "Finish chapter 13"]

# "w" = write (create or ERASE)
with open("todo.txt", "w", encoding="utf-8") as f:
    for item in lines:
        f.write(item + "\n")

# "a" = append (add to end)
with open("todo.txt", "a", encoding="utf-8") as f:
    f.write("Sleep well\n")

with open("todo.txt", encoding="utf-8") as f:
    print(f.read())
