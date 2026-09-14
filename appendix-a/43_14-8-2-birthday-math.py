"""Appendix A: Solutions to the Exercises
14.8.2 Birthday math

Example from "Python from Absolute Zero".
"""

from datetime import date

def days_until_birthday(month, day):
    today = date.today()
    birthday = date(today.year, month, day)
    if birthday < today:                       # already passed this year
        birthday = date(today.year + 1, month, day)
    return (birthday - today).days

print(days_until_birthday(3, 15), "days")
