"""Chapter 6: Making Decisions with if
Example 2: A Login Check, Two Ways

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

username = input("User: ")
password = input("Pass: ")

# Version 1: nested
if username == "admin":
    if password == "secret123":
        print("Welcome, admin!")
    else:
        print("Wrong password.")
else:
    print("Unknown user.")

# Version 2: flat
if username == "admin" and password == "secret123":
    print("Welcome, admin!")
else:
    print("Login failed.")
