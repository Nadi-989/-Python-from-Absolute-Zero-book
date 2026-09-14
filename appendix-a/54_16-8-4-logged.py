"""Appendix A: Solutions to the Exercises
16.8.4 @logged

Example from "Python from Absolute Zero".
"""

from functools import wraps

def logged(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        arg_text = ", ".join([repr(a) for a in args] +
                             [f"{k}={v!r}" for k, v in kwargs.items()])
        print(f"-> {func.__name__}({arg_text})")
        return func(*args, **kwargs)
    return wrapper

@logged
def add(a, b):
    return a + b

@logged
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(add(2, 3))
print(greet("Sara", greeting="Marhaba"))
