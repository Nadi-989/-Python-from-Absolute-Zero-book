"""Chapter 8: Functions — Building Your Own Commands
Example 2: Functions Calling Functions

Example from "Python from Absolute Zero".
"""

def line_total(price, qty):
    return price * qty

def format_line(item, price, qty):
    total = line_total(price, qty)
    return f"{item:<10} x{qty}  = {total:>7,.0f}"

def print_receipt(items):
    print("=" * 26)
    grand = 0
    for item, price, qty in items:
        print(format_line(item, price, qty))
        grand += line_total(price, qty)
    print("=" * 26)
    print(f"{'TOTAL':<10}     = {grand:>7,.0f}")

print_receipt([("Tea", 1500, 2), ("Kebab", 6000, 3), ("Water", 500, 1)])
