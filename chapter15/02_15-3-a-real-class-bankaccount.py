"""Chapter 15: Object-Oriented Programming — Modeling the World
15.3 A Real Class: BankAccount

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (ValueError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount
        self.history.append(f"+{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.history.append(f"-{amount}")

    def __str__(self):
        return f"{self.owner}: ${self.balance:.2f}"

acc = BankAccount("Sara", 100)
acc.deposit(50)
acc.withdraw(30)
print(acc)
print(acc.history)

acc.withdraw(1000)
