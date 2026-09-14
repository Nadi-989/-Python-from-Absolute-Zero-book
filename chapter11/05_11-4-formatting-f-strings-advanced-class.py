"""Chapter 11: Strings in Depth — The Craft of Text
11.4 Formatting: f-Strings, Advanced Class

Example from "Python from Absolute Zero".
"""

items = [("Coffee", 4.5), ("Sandwich", 12.0), ("Cake", 7.25)]

print(f"{'ITEM':<12}{'PRICE':>8}")
print("-" * 20)
for name, price in items:
    print(f"{name:<12}{price:>8.2f}")
print("-" * 20)
print(f"{'TOTAL':<12}{sum(p for _, p in items):>8.2f}")
