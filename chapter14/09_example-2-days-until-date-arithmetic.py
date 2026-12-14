"""Chapter 14: Modules and pip — Standing on Shoulders
Example 2: Days Until — Date Arithmetic

Example from "Python from Absolute Zero".
"""

from datetime import date, timedelta

def days_until(target):
    return (target - date.today()).days

new_year = date(date.today().year + 1, 1, 1)
exam = date.today() + timedelta(days=36)   # 36 days from today

print(f"Today: {date.today()}")
print(f"Days until New Year: {days_until(new_year)}")
print(f"Days until the exam: {days_until(exam)}")
print(f"The exam is on a {exam.strftime('%A')}")
