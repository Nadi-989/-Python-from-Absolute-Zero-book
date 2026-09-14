"""Chapter 15: Object-Oriented Programming — Modeling the World
Example 2: Countdown Timer Objects — Independent State

Example from "Python from Absolute Zero".
"""

class Countdown:
    def __init__(self, name, seconds):
        self.name = name
        self.remaining = seconds

    def tick(self, amount=1):
        self.remaining = max(0, self.remaining - amount)

    def is_done(self):
        return self.remaining == 0

    def __str__(self):
        status = "DONE" if self.is_done() else f"{self.remaining}s left"
        return f"[{self.name}: {status}]"

egg = Countdown("Egg", 5)
bread = Countdown("Bread", 8)

for second in range(6):
    egg.tick()
    bread.tick()

print(egg, bread)
