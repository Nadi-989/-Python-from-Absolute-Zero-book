"""Chapter 4: Variables and Data Types — Teaching Programs to Remember
4.5 Type Conversion — and the input() Trap

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

age_text = input("How old are you? ")   # "25"  (a string)
age = int(age_text)                      # 25   (now a real number)
print("Next year you will be", age + 1)

# Or, as it is usually written, in one line:
age = int(input("How old are you? "))
