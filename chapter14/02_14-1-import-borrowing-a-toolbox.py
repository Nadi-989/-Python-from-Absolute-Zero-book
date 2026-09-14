"""Chapter 14: Modules and pip — Standing on Shoulders
14.1 import: Borrowing a Toolbox

Example from "Python from Absolute Zero".
"""

from random import randint, choice

print(randint(1, 6))                      # a die roll - no prefix needed
print(choice(["rock", "paper", "scissors"]))

import datetime as dt                     # alias
print(dt.date.today())
