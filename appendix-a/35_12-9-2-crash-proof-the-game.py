"""Appendix A: Solutions to the Exercises
12.9.2 Crash-proof the game

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

from random import randint

def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Whole numbers only.")

secret = randint(1, 100)
attempts = 0

while True:
    guess = ask_int("Your guess (1-100): ")
    attempts += 1
    if guess < secret:
        print("  Higher!")
    elif guess > secret:
        print("  Lower!")
    else:
        print(f"Correct in {attempts} attempts!")
        break
