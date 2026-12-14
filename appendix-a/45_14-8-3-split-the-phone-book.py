"""Appendix A: Solutions to the Exercises
14.8.3 Split the phone book

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

# main.py
import storage

def main():
    contacts = storage.load()
    while True:
        cmd = input("(a)dd, (f)ind, (q)uit: ").strip().lower()
        if cmd == "a":
            name = input("Name: ").strip()
            contacts[name] = input("Number: ").strip()
        elif cmd == "f":
            print(contacts.get(input("Name: ").strip(), "-- not found --"))
        elif cmd == "q":
            storage.save(contacts)
            break

if __name__ == "__main__":
    main()
