"""Appendix A: Solutions to the Exercises
8.8.3 Temperature suite

Example from "Python from Absolute Zero".
"""

def c_to_f(c):
    return c * 9 / 5 + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

print(f_to_c(c_to_f(100)))
