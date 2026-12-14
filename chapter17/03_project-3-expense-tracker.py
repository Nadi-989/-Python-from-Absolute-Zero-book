"""Chapter 17: The Projects — Where Knowledge Becomes Skill
Project 3: An Expense Tracker with Reports

Example from "Python from Absolute Zero".
"""

import csv
from datetime import date
from collections import defaultdict

FILENAME = "expenses.csv"

def add_expense(category, amount):
    with open(FILENAME, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([date.today(), category, amount])

def load_totals():
    totals = defaultdict(float)
    try:
        with open(FILENAME, newline="", encoding="utf-8") as f:
            for day, category, amount in csv.reader(f):
                totals[category] += float(amount)
    except FileNotFoundError:
        pass
    return totals

def report():
    totals = load_totals()
    if not totals:
        print("No expenses recorded yet.")
        return
    grand = sum(totals.values())
    print(f"\n{'CATEGORY':<14}{'TOTAL':>10}{'SHARE':>8}")
    print("-" * 32)
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"{cat:<14}{amt:>10.2f}{amt/grand:>8.1%}")
    print("-" * 32)
    print(f"{'TOTAL':<14}{grand:>10.2f}")

# start the demo from an empty ledger
open(FILENAME, "w", encoding="utf-8").close()
add_expense("food", 12.50)
add_expense("transport", 4.00)
add_expense("food", 8.25)
add_expense("books", 15.00)
report()
