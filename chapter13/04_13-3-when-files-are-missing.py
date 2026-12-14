"""Chapter 13: Files — Programs That Remember
13.3 When Files Are Missing

Example from "Python from Absolute Zero".
"""

def load_high_score():
    try:
        with open("highscore.txt", encoding="utf-8") as f:
            return int(f.read())
    except FileNotFoundError:
        return 0        # first run ever - a perfectly normal situation

print(f"High score so far: {load_high_score()}")
