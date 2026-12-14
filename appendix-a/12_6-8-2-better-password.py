"""Appendix A: Solutions to the Exercises
6.8.2 Better password

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

password = input("Password: ")

if password == "python123":
    print("Access granted.")
elif len(password) < 8:
    print("Denied - under 8 characters, so it cannot be right.")
else:
    print("Denied.")
