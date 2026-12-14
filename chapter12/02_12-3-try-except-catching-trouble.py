"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.3 try / except: Catching Trouble

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

try:
    age = int(input("Your age: "))
    print(f"In a decade you will be {age + 10}")
except ValueError:
    print("That is not a number I can work with!")

print("Program continues normally...")
