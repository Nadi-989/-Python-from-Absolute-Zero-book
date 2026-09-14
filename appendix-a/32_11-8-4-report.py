"""Appendix A: Solutions to the Exercises
11.8.4 Report

Example from "Python from Absolute Zero".
"""

basket = {"apples": 3, "bread": 1, "milk": 2}

print(f"{'ITEM':<10}{'QTY':>5}")
print("-" * 15)
for item, qty in basket.items():
    print(f"{item:<10}{qty:>5}")
print("-" * 15)
print(f"{'TOTAL':<10}{sum(basket.values()):>5}")
