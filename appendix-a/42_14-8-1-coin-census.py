"""Appendix A: Solutions to the Exercises
14.8.1 Coin census

Example from "Python from Absolute Zero".
"""

import random

heads = 0
flips = 10_000
for _ in range(flips):
    if random.choice(["H", "T"]) == "H":
        heads += 1

print(f"Heads: {heads} ({heads / flips:.1%})")
