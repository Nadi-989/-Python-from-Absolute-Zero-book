"""Chapter 17: The Projects — Where Knowledge Becomes Skill
Project 1: A To-Do Manager That Remembers

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

import json

FILENAME = "tasks.json"

def load_tasks():
    try:
        with open(FILENAME, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)

def show(tasks):
    if not tasks:
        print("  Nothing here - enjoy your day!")
        return
    for i, t in enumerate(tasks, start=1):
        mark = "[x]" if t["done"] else "[ ]"
        print(f"  {i}. {mark} {t['title']}")

def ask_int(prompt, maximum):
    while True:
        try:
            n = int(input(prompt))
            if 1 <= n <= maximum:
                return n
        except ValueError:
            pass
        print(f"  Enter a number from 1 to {maximum}.")

def main():
    tasks = load_tasks()
    print(f"Welcome back - {len(tasks)} task(s) on file.")
    while True:
        print("\n1) Show  2) Add  3) Complete  4) Quit")
        choice = input("> ").strip()
        if choice == "1":
            show(tasks)
        elif choice == "2":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
        elif choice == "3":
            show(tasks)
            if tasks:
                n = ask_int("Complete which? ", len(tasks))
                tasks[n - 1]["done"] = True
        elif choice == "4":
            save_tasks(tasks)
            print("Saved. See you!")
            break

if __name__ == "__main__":
    main()
