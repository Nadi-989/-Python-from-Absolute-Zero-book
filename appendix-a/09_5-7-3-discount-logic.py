"""Appendix A: Solutions to the Exercises
5.7.3 Discount logic

Example from "Python from Absolute Zero".
"""

price = 120
is_member = True
gets_discount = price > 100 or is_member
print(gets_discount)
