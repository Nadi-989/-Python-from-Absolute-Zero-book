"""Chapter 18: The Road Ahead
Taste 1: Your First Automated Test (pytest)

Example from "Python from Absolute Zero".
"""

# bmi.py
def classify(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    return "overweight"

def test_classify():
    assert classify(17.0) == "underweight"
    assert classify(22.0) == "normal"
    assert classify(24.9) == "normal"      # boundary!
    assert classify(25.0) == "overweight"  # boundary!
