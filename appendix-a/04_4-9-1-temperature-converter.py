"""Appendix A: Solutions to the Exercises
4.9.1 Temperature converter

Example from "Python from Absolute Zero".
"""

celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}C = {fahrenheit:.1f}F")
