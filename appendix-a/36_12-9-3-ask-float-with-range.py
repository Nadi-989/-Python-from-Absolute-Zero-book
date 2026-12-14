"""Appendix A: Solutions to the Exercises
12.9.3 ask_float with range

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

def ask_float(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Not a number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"  Must be between {minimum} and {maximum}.")

mark = ask_float("Mark (0-100): ", 0, 100)
