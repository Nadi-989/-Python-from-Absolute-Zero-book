"""Appendix A: Solutions to the Exercises
6.8.2 Better password

Example from "Python from Absolute Zero".
"""

password = input("Password: ")

if password == "python123":
    print("Access granted.")
elif len(password) < 8:
    print("Denied - and that was under 8 characters, so it cannot be right.")
else:
    print("Denied.")
