"""Chapter 9: Lists — One Name, Many Values
9.3 Lists Are Mutable: Changing Them in Place

Example from "Python from Absolute Zero".
"""

tasks = ["email client", "fix bug"]

tasks.append("write report")       # add to the end
tasks.insert(0, "morning meeting") # squeeze in at position 0
tasks[1] = "email BIG client"      # replace by index
print(tasks)

tasks.remove("fix bug")            # remove by value
done = tasks.pop()                 # remove last item AND hand it back
print(f"Just finished: {done}")
print(tasks)
