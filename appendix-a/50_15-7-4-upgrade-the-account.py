"""Appendix A: Solutions to the Exercises
15.7.4 Upgrade the account

Example from "Python from Absolute Zero".
"""

def transfer(self, other, amount):
    """Move money to another account, reusing the guarded methods."""
    self.withdraw(amount)        # raises if funds are insufficient
    other.deposit(amount)        # raises if the amount is not positive
    self.history.append(f"-> {other.owner} {amount}")
