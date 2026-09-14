"""Chapter 9: Lists — One Name, Many Values
9.4 The Standard Toolbox

Example from "Python from Absolute Zero".
"""

nums = [3, 1, 4, 1, 5, 9, 2, 6]

print(sum(nums), max(nums), min(nums))   # 31 9 1
print(9 in nums)                          # True  (membership test)
print(nums.count(1))                      # 2     (how many 1s?)

print(sorted(nums))    # a NEW sorted copy; original untouched
nums.sort()            # sorts the original, in place
nums.reverse()         # reverses in place
print(nums)
