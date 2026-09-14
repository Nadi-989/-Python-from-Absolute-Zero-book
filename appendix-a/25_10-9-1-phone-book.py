"""Appendix A: Solutions to the Exercises
10.9.1 Phone book

Example from "Python from Absolute Zero".
"""

contacts = {}

while True:
    command = input("\nadd / find / delete / list / quit: ").strip().lower()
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
