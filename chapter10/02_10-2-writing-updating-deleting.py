"""Chapter 10: Dictionaries — Data with Labels
10.2 Writing, Updating, Deleting

Example from "Python from Absolute Zero".
"""

# --- setup carried over from the previous example in this section ---
student = {
    "name": "Sara",
    "age": 21,
    "major": "Computer Science",
    "gpa": 3.8,
}

print(student["name"])
print(student["gpa"])
print(len(student))
# --- end of carried-over setup ---

student["email"] = "sara@uni.edu"   # new key? -> pair is ADDED
student["age"] = 22                 # existing key? -> value UPDATED
del student["gpa"]                  # remove a pair entirely
print(student)
