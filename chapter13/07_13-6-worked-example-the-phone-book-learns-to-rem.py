"""Chapter 13: Files — Programs That Remember
13.6 Worked Example: The Phone Book Learns to Remember

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

import json

FILENAME = "contacts.json"

def load_contacts():
    try:
        with open(FILENAME, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_contacts(contacts):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)

def main():
    contacts = load_contacts()
    print(f"Loaded {len(contacts)} contact(s).")
    while True:
        cmd = input("\n(a)dd, (f)ind, (q)uit: ").strip().lower()
        if cmd == "a":
            name = input("Name: ").strip()
            contacts[name] = input("Number: ").strip()
        elif cmd == "f":
            name = input("Name: ").strip()
            print(contacts.get(name, "-- not found --"))
        elif cmd == "q":
            save_contacts(contacts)
            print("Saved. Goodbye!")
            break

main()
