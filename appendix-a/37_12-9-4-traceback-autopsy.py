"""Appendix A: Solutions to the Exercises
12.9.4 Traceback autopsy

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (IndexError) — the book uses it to show
what the error looks like and how to read the traceback.
"""

[1, 2, 3][5]        # IndexError: list index out of range
"5" + 3             # TypeError: can only concatenate str (not "int") to str
{"a": 1}["b"]       # KeyError: 'b'
