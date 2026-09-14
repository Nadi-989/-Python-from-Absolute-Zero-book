"""Chapter 4: Variables and Data Types — Teaching Programs to Remember
Example 2: Watching a Variable Evolve

Example from "Python from Absolute Zero".
"""

battery = 100
print(f"Morning: {battery}%")

battery = battery - 35        # a long commute of videos
battery = battery - 20        # afternoon browsing
print(f"Evening: {battery}%")

battery = battery + 50        # a partial charge at dinner
battery = battery - 15        # late-night reading
print(f"Bedtime: {battery}%")
