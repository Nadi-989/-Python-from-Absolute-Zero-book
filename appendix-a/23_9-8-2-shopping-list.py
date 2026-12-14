"""Appendix A: Solutions to the Exercises
9.8.2 Shopping list

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

items = []

while True:
    command = input("\nadd / show / remove / quit: ").strip().lower()
    if command == "add":
        item = input("Item: ").strip()
        if item:
            items.append(item)
    elif command == "show":
        if not items:
            print("  (empty)")
        for i, item in enumerate(items, start=1):
            print(f"  {i}. {item}")
    elif command == "remove":
        item = input("Remove which item? ").strip()
        if item in items:
            items.remove(item)
        else:
            print("  Not on the list.")
    elif command == "quit":
        break
