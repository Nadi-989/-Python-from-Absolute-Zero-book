"""Chapter 8: Functions — Building Your Own Commands
8.5 Scope: Every Function Is Its Own Room

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (NameError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

# --- setup carried over from the previous example in this section ---
def add(a, b):
    return a + b

result = add(3, 4)        # the returned 7 lands in result
print(result)              # 7
print(add(10, 20) * 2)     # returned values plug into expressions: 60

def shout(text):
    print(text.upper() + "!!!")    # prints, but returns nothing

x = shout("hello")
print(x)
# --- end of carried-over setup ---

# --- setup carried over from the previous example in this section ---
def power(base, exponent=2):
    return base ** exponent

print(power(6))        # exponent omitted -> uses default 2 -> 36
print(power(2, 10))    # default overridden -> 1024
# --- end of carried-over setup ---

def calculate():
    secret = 42       # a LOCAL variable
    return secret

print(calculate())    # 42 - the value escapes via return
print(secret)         # but the variable itself does not!
