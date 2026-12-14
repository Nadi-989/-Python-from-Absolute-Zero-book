"""Chapter 12: Errors and Exceptions — Programming for the Real World
Example 1: Limited Retries

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

def login(correct_pin, max_attempts=3):
    for attempt in range(1, max_attempts + 1):
        try:
            pin = int(input(f"PIN (attempt {attempt}/{max_attempts}): "))
        except ValueError:
            print("  Digits only!")
            continue
        if pin == correct_pin:
            return True
        print("  Wrong PIN.")
    return False

if login(4321):
    print("Vault opened.")
else:
    print("Card blocked. Visit your branch.")
