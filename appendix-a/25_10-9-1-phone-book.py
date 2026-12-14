"""Appendix A: Solutions to the Exercises
10.9.1 Phone book

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

contacts = {}

while True:
    menu = "\nadd / find / delete / list / quit: "
    command = input(menu).strip().lower()
    if command == "add":
        name = input("Name: ").strip()
        contacts[name] = input("Number: ").strip()
    elif command == "find":
        name = input("Name: ").strip()
        print(" ", contacts.get(name, "-- not found --"))
    elif command == "delete":
        name = input("Name: ").strip()
        if name in contacts:
            del contacts[name]
        else:
            print("  No such contact.")
    elif command == "list":
        for name, number in contacts.items():
            print(f"  {name:<15} {number}")
    elif command == "quit":
        break
