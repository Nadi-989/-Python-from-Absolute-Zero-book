"""Appendix A: Solutions to the Exercises
16.8.3 Infinite Fibonacci

Example from "Python from Absolute Zero".
"""

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

for i, value in enumerate(fibonacci()):
    if i == 10:
        break
    print(value, end=" ")
