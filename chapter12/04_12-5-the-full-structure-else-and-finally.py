"""Chapter 12: Errors and Exceptions — Programming for the Real World
12.5 The Full Structure: else and finally

Example from "Python from Absolute Zero".
"""

try:
    f = open("data.txt", encoding="utf-8")
except FileNotFoundError:
    print("File missing - using defaults.")
else:
    print("File opened; processing...")   # runs only if try SUCCEEDED
    f.close()
finally:
    print("Cleanup complete.")            # runs ALWAYS, success or failure
