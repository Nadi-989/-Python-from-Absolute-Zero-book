"""Chapter 14: Modules and pip — Standing on Shoulders
14.3 Writing Your Own Modules

Example from "Python from Absolute Zero".
"""

# helpers.py
def c_to_f(celsius):
    """Celsius -> Fahrenheit."""
    return celsius * 9 / 5 + 32

def format_money(amount):
    return f"${amount:,.2f}"
