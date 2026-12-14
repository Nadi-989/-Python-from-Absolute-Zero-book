"""Chapter 17: The Projects — Where Knowledge Becomes Skill
Bonus 1: Rock, Paper, Scissors (Best of Five)

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

import random

OPTIONS = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def get_choice():
    while True:
        choice = input("rock/paper/scissors: ").strip().lower()
        if choice in OPTIONS:
            return choice
        print("  Invalid choice.")

def play():
    you = computer = 0
    while you < 3 and computer < 3:
        player = get_choice()
        cpu = random.choice(OPTIONS)
        print(f"  Computer chose {cpu}")
        if player == cpu:
            print("  Tie!")
        elif BEATS[player] == cpu:
            you += 1
            print(f"  You win the round ({you}-{computer})")
        else:
            computer += 1
            print(f"  Computer wins the round ({you}-{computer})")
    print("VICTORY!" if you == 3 else "Defeat...")

play()
