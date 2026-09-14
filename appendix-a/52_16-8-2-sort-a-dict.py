"""Appendix A: Solutions to the Exercises
16.8.2 Sort a dict

Example from "Python from Absolute Zero".
"""

scores = {"ali": 85, "sara": 95, "omar": 78}

for name, score in sorted(scores.items(), key=lambda kv: kv[1], reverse=True):
    print(f"{name:<6} {score}")
