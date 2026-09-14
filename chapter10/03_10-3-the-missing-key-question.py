"""Chapter 10: Dictionaries — Data with Labels
10.3 The Missing-Key Question

Example from "Python from Absolute Zero".
This example RAISES ON PURPOSE (KeyError) — the book uses it to show
what the error looks like and how to read the traceback.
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

# --- setup carried over from the previous example in this section ---
student["email"] = "sara@uni.edu"   # new key? -> pair is ADDED
student["age"] = 22                 # existing key? -> value UPDATED
del student["gpa"]                  # remove a pair entirely
print(student)
# --- end of carried-over setup ---

print(student.get("phone"))              # None - a shrug, not a crash
print(student.get("phone", "not set"))   # or supply your own fallback
print("email" in student)                # or just ask first: True

print(student["phone"])                  # brackets are less forgiving...
