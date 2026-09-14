"""Chapter 8: Functions — Building Your Own Commands
8.2 Parameters: Functions with Inputs

Example from "Python from Absolute Zero".
"""

def greet(name, time_of_day):
    print(f"Good {time_of_day}, {name}!")

greet("Fatima", "morning")
greet("Hassan", "evening")
greet(time_of_day="afternoon", name="Noor")   # keyword arguments: any order
