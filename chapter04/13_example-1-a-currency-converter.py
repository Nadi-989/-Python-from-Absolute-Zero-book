"""Chapter 4: Variables and Data Types — Teaching Programs to Remember
Example 1: A Currency Converter

Example from "Python from Absolute Zero".
"""

RATE = 1460          # dinars per dollar (CAPS = "please treat as constant")

dollars = float(input("Amount in USD: "))
dinars = dollars * RATE

print(f"${dollars:,.2f} = {dinars:,.0f} IQD")
