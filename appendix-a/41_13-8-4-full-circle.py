"""Appendix A: Solutions to the Exercises
13.8.4 Full circle

Example from "Python from Absolute Zero".
"""

def find(contacts, name):
    """Case-insensitive lookup."""
    target = name.strip().lower()
    for stored_name, number in contacts.items():
        if stored_name.lower() == target:
            return number
    return None

def delete(contacts, name):
    target = name.strip().lower()
    for stored_name in list(contacts):      # list() so we can delete safely
        if stored_name.lower() == target:
            del contacts[stored_name]
            return True
    return False
