"""Chapter 9: Lists — One Name, Many Values
9.2 Slicing: Cutting Out a Piece

Example from "Python from Absolute Zero".
"""

week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

print(week[0:5])     # workdays
print(week[5:])      # weekend  (omitted stop = "to the end")
print(week[:3])      # omitted start = "from the beginning"
print(week[::2])     # every second day
print(week[::-1])    # the whole week, reversed
