"""Chapter 8: Functions — Building Your Own Commands
Example 1: is_prime — Early Return in Action

Example from "Python from Absolute Zero".
"""

def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False        # found a divisor - answer known, leave NOW
    return True                 # survived the whole loop - prime

for number in [2, 9, 13, 20, 29]:
    print(number, "prime?" , is_prime(number))
