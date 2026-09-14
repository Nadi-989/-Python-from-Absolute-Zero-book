"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.6 raise: Throwing Your Own Exceptions

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (ValueError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

def set_discount(percent):
    if not 0 <= percent <= 100:
        raise ValueError(f"Discount must be 0-100, got {percent}")
    print(f"Discount set to {percent}%")

set_discount(30)
set_discount(150)
