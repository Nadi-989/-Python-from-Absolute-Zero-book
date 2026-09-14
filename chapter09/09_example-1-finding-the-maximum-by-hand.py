"""Chapter 9: Lists — One Name, Many Values
Example 1: Finding the Maximum by Hand

Example from "Python from Absolute Zero".
"""

temperatures = [31, 38, 35, 42, 29, 40]

hottest = temperatures[0]        # champion starts as the first item
hottest_day = 0
for day, temp in enumerate(temperatures):
    if temp > hottest:           # challenger beats champion?
        hottest = temp
        hottest_day = day

print(f"Hottest: {hottest} degrees on day {hottest_day}")
