# helpers.py
def c_to_f(celsius):
    """Celsius -> Fahrenheit."""
    return celsius * 9 / 5 + 32

def format_money(amount):
    return f"${amount:,.2f}"
