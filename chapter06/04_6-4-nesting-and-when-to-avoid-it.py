"""Chapter 6: Making Decisions with if
6.4 Nesting, and When to Avoid It

Example from "Python from Absolute Zero".
"""

logged_in = True
role = "admin"

if logged_in:
    if role == "admin":
        print("Admin dashboard loading...")
    else:
        print("User homepage loading...")
else:
    print("Please log in first.")
