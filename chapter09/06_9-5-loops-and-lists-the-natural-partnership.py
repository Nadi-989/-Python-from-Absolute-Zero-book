"""Chapter 9: Lists — One Name, Many Values
9.5 Loops and Lists: The Natural Partnership

Example from "Python from Absolute Zero".
"""

podium = ["Sara", "Ali", "Omar"]
for rank, name in enumerate(podium, start=1):
    print(f"{rank}. {name}")
