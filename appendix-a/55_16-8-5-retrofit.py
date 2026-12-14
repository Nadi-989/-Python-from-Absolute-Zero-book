"""Appendix A: Solutions to the Exercises
16.8.5 Retrofit

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

def read_positive(prompt: str) -> float:
    value = float(input(prompt))
    while value <= 0:
        value = float(input("Must be positive. Try again: "))
    return value

def compute_bmi(weight: float, height: float) -> float:
    return weight / height ** 2

def classify(bmi: float) -> str:
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    return "overweight"
