"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.2 Learning to Read a Traceback

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (KeyError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

def get_price(items, name):
    return items[name]

menu = {"coffee": 4.5, "tea": 3.0}
print(get_price(menu, "juice"))
