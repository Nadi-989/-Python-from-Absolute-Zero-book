"""Appendix A: Solutions to the Exercises
11.8.5 Username generator

Example from "Python from Absolute Zero".
"""

def make_username(full_name):
    parts = full_name.strip().split()
    first, last = parts[0], parts[-1]
    return (first[0] + last).lower().replace("-", "")

print(make_username("Sara Al-Rawi"))
print(make_username("ahmed kareem hassan"))
