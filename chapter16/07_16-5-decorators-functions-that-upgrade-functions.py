"""Chapter 16: Pythonic Code — Writing Like a Native
16.5 Decorators: Functions That Upgrade Functions

Example from "Python from Absolute Zero".
"""

from functools import wraps

def timed(func):
    @wraps(func)              # copy name, docstring and metadata across
    def wrapper(*args, **kwargs):
        ...
        return func(*args, **kwargs)
    return wrapper
