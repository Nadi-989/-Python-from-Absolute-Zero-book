"""Chapter 9: Lists — One Name, Many Values
9.5 Loops and Lists: The Natural Partnership

Example from "Python from Absolute Zero".
"""

prices = [12.50, 8.00, 30.75, 4.25]

total = 0
expensive = []
for price in prices:
    total += price
    if price > 10:
        expensive.append(price)

print(f"Total: {total:.2f}")
print(f"Items over 10: {expensive}")
