"""Chapter 12: Errors and Exceptions — Programming for the Real World
Example 2: Which Exception Was It? Catching the Object

Example from "Python from Absolute Zero".
"""

raw_ages = ["25", "17", "abc", "-3", "40"]

valid = []
for raw in raw_ages:
    try:
        age = int(raw)
        if age < 0:
            raise ValueError(f"negative age {age}")
        valid.append(age)
    except ValueError as e:
        print(f"  Skipping {raw!r}: {e}")

print(f"Clean data: {valid}, average {sum(valid)/len(valid):.1f}")
