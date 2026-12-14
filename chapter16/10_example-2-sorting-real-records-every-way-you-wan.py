"""Chapter 16: Pythonic Code — Writing Like a Native
Example 2: Sorting Real Records Every Way You Want

Example from "Python from Absolute Zero".
"""

products = [
    {"name": "Laptop", "price": 950, "stock": 3},
    {"name": "Mouse", "price": 18, "stock": 41},
    {"name": "Monitor", "price": 220, "stock": 0},
    {"name": "Keyboard", "price": 45, "stock": 12},
]

by_price = sorted(products, key=lambda p: p["price"])
cheapest = by_price[0]
print("Cheapest:", cheapest["name"])

in_stock_by_value = sorted(
    (p for p in products if p["stock"] > 0),
    key=lambda p: p["price"] * p["stock"],
    reverse=True,
)
for p in in_stock_by_value:
    value = p["price"] * p["stock"]
    print(f'{p["name"]:<9} inventory value {value:>6}')
