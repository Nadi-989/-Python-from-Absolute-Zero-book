"""Chapter 8: Functions — Building Your Own Commands
8.3 return: Functions with Outputs

Example from "Python from Absolute Zero".
"""

def add(a, b):
    return a + b

result = add(3, 4)        # the returned 7 lands in result
print(result)              # 7
print(add(10, 20) * 2)     # returned values plug into expressions: 60

def shout(text):
    print(text.upper() + "!!!")    # prints, but returns nothing

x = shout("hello")
print(x)
