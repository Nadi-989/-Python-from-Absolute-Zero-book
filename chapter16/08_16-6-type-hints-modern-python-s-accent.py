"""Chapter 16: Pythonic Code — Writing Like a Native
16.6 Type Hints: Modern Python's Accent

Example from "Python from Absolute Zero".
"""

def total_price(prices: list[float], tax_rate: float = 0.25) -> float:
    """Sum the prices and apply tax."""
    return sum(prices) * (1 + tax_rate)

print(total_price([10.0, 30.0]))
