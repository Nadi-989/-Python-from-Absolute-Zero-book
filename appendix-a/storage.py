# storage.py
import json

FILENAME = "contacts.json"

def load():
    try:
        with open(FILENAME, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save(contacts):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)
