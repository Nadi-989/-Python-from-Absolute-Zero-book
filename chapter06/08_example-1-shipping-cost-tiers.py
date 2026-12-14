"""Chapter 6: Making Decisions with if
Example 1: Shipping Cost Tiers

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

weight = float(input("Package weight (kg): "))

if weight <= 0:
    print("Invalid weight!")
elif weight <= 1:
    cost = 3000
elif weight <= 5:
    cost = 7000
elif weight <= 20:
    cost = 15000
else:
    cost = 15000 + (weight - 20) * 1000   # base + per extra kg

if weight > 0:
    print(f"Shipping: {cost:,.0f} IQD")
