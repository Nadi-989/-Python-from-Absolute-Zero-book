"""Appendix A: Solutions to the Exercises
11.8.3 Parser

Example from "Python from Absolute Zero".
"""

raw = "name:Ali;age:25;city:Baghdad"

record = {}
for pair in raw.split(";"):
    key, value = pair.split(":")
    record[key] = value

print(record)
print(record["city"])
