"""Chapter 13: Files — Programs That Remember
13.2 Writing Files

Example from "Python from Absolute Zero".
"""

lines = ["Buy groceries", "Call the dentist", "Finish chapter 13"]

with open("todo.txt", "w") as f:          # "w" = write (create or ERASE)
    for item in lines:
        f.write(item + "\n")

with open("todo.txt", "a") as f:          # "a" = append (add to end)
    f.write("Sleep well\n")

with open("todo.txt") as f:
    print(f.read())
