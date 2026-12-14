"""Appendix A: Solutions to the Exercises
8.8.4 Refactor your calculator

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def calculate(a, b, op):
    if op == "+":
        return add(a, b)
    if op == "-":
        return subtract(a, b)
    if op == "*":
        return multiply(a, b)
    if op == "/":
        return divide(a, b)
    return None

def main():
    a = float(input("First number: "))
    op = input("Operation (+ - * /): ")
    b = float(input("Second number: "))
    result = calculate(a, b, op)
    print("Result:", result if result is not None else "invalid")

main()
