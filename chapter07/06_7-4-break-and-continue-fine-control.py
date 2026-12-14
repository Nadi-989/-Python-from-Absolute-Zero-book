"""Chapter 7: Loops — Making the Computer Do the Boring Part
7.4 break and continue: Fine Control

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

while True:
    command = input("Enter a word (or 'quit' to stop): ")
    if command == "quit":
        print("Goodbye!")
        break
    print(f"You said: {command.upper()}!")
