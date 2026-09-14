"""Chapter 5: Operators — The Verbs of Programming
Example 2: Is This Year a Leap Year?

Example from "Python from Absolute Zero".
"""

year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"{year}: {is_leap}")

for test in [2024, 1900, 2000]:      # sneak preview of Chapter 7!
    result = (test % 4 == 0 and test % 100 != 0) or (test % 400 == 0)
    print(test, "->", result)
