"""Chapter 13: Files — Programs That Remember
13.5 Structured Data 2: JSON

Example from "Python from Absolute Zero".
"""

import json

profile = {
    "name": "Sara",
    "level": 7,
    "skills": ["Python", "SQL"],
    "settings": {"theme": "dark", "sound": True},
}

with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(profile, f, indent=2)          # Python object -> file

with open("profile.json", encoding="utf-8") as f:
    loaded = json.load(f)                    # file -> Python object

print(loaded["settings"]["theme"])
print(loaded["skills"][0])
