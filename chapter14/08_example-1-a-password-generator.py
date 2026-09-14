"""Chapter 14: Modules and pip — Standing on Shoulders
Example 1: A Password Generator

Example from "Python from Absolute Zero".
"""

import random
import string

def make_password(length=12):
    letters = string.ascii_letters      # a-z + A-Z
    digits = string.digits              # 0-9
    symbols = "!@#$%&*"
    pool = letters + digits + symbols
    chars = [random.choice(pool) for _ in range(length)]
    return "".join(chars)

for _ in range(3):
    print(make_password())
