"""Chapter 4: Variables and Data Types — Teaching Programs to Remember
4.7 Putting It All Together

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

# Restaurant bill splitter
print("=== Bill Splitter ===")

total = float(input("Bill total: "))
people = int(input("Number of people: "))
tip_percent = float(input("Tip percentage: "))

tip = total * (tip_percent / 100)
grand_total = total + tip
per_person = grand_total / people

print(f"\nTip amount:   {tip:.2f}")
print(f"Grand total:  {grand_total:.2f}")
print(f"Each person pays: {per_person:.2f}")
