"""Appendix A: Solutions to the Exercises
14.8.4 Counter revisited

Example from "Python from Absolute Zero".
"""

from collections import Counter

counts = Counter("programming")
print(counts.most_common(3))
