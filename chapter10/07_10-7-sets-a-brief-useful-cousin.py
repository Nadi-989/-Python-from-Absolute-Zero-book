"""Chapter 10: Dictionaries — Data with Labels
10.7 Sets: A Brief, Useful Cousin

Example from "Python from Absolute Zero".
"""

votes = ["ali", "sara", "ali", "omar", "sara", "ali"]
unique = set(votes)
print(unique)
print(f"{len(votes)} votes from {len(unique)} voters")

py_devs = {"ali", "sara", "omar"}
js_devs = {"sara", "lina"}
print(py_devs & js_devs)    # intersection: in both
print(py_devs | js_devs)    # union: in either
print(py_devs - js_devs)    # difference: py only
