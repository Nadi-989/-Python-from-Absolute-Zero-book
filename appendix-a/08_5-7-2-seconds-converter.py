"""Appendix A: Solutions to the Exercises
5.7.2 Seconds converter

Example from "Python from Absolute Zero".
"""

total = 10000
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60
print(f"{hours}h {minutes}m {seconds}s")
