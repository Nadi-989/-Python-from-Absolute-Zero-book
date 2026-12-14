"""Chapter 16: Pythonic Code — Writing Like a Native
16.5 Decorators: Functions That Upgrade Functions

Example from "Python from Absolute Zero".
"""

import time

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"[{func.__name__} took {time.time() - start:.3f}s]")
        return result
    return wrapper

@timed
def slow_sum(n):
    return sum(range(n))

print(slow_sum(10_000_000))
