"""Chapter 14: Modules and pip — Standing on Shoulders
Example 2: Days Until — Date Arithmetic

Example from "Python from Absolute Zero".
"""

from datetime import date

def days_until(target):
    return (target - date.today()).days

new_year = date(2027, 1, 1)
exam = date(2026, 10, 20)

print(f"Today: {date.today()}")
print(f"Days until New Year: {days_until(new_year)}")
print(f"Days until the exam: {days_until(exam)}")
print(f"The exam is on a {exam.strftime('%A')}")
