"""Appendix A: Solutions to the Exercises
16.8.2 Sort a dict

Example from "Python from Absolute Zero".
"""

scores = {"ali": 85, "sara": 95, "omar": 78}

ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
for name, score in ranked:
    print(f"{name:<6} {score}")
