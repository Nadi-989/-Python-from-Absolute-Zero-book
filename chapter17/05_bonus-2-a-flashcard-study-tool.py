"""Chapter 17: The Projects — Where Knowledge Becomes Skill
Bonus 2: A Flashcard Study Tool

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

import random

cards = {
    "What does len() return?": "the number of items",
    "Which mode appends to a file?": "a",
    "What does a function without return give back?": "None",
    "Which loop is best when iterations are unknown?": "while",
}

def study(cards, rounds=3):
    questions = list(cards)
    random.shuffle(questions)
    known = 0
    for q in questions[:rounds]:
        input(f"Q: {q}  (Enter to reveal)")
        print(f"A: {cards[q]}")
        if input("Did you know it? (y/n): ").strip().lower() == "y":
            known += 1
    print(f"\nSelf-score: {known}/{rounds}")

study(cards)
