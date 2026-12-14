"""Chapter 17: The Projects — Where Knowledge Becomes Skill
Project 2: A Quiz Engine (Object-Oriented)

Example from "Python from Absolute Zero".

This example is INTERACTIVE: it calls input() and waits for you to type.
"""

class Question:
    def __init__(self, text, options, answer_index):
        self.text = text
        self.options = options
        self.answer_index = answer_index

    def ask(self):
        print(f"\n{self.text}")
        for i, option in enumerate(self.options, start=1):
            print(f"  {i}) {option}")
        while True:
            try:
                choice = int(input("Your answer: "))
                if 1 <= choice <= len(self.options):
                    return choice - 1 == self.answer_index
            except ValueError:
                pass
            print(f"  Enter 1-{len(self.options)}.")

    def correct_text(self):
        return self.options[self.answer_index]


class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.missed = []

    def run(self):
        for q in self.questions:
            if q.ask():
                print("  Correct!")
                self.score += 1
            else:
                print("  Not quite.")
                self.missed.append(q)
        self.report()

    def report(self):
        total = len(self.questions)
        share = self.score / total
        print(f"\nFinal score: {self.score}/{total} ({share:.0%})")
        if self.missed:
            print("Review these:")
            for q in self.missed:
                print(f"  - {q.text} -> {q.correct_text()}")


questions = [
    Question("What does len('hello') return?", ["4", "5", "6"], 1),
    Question("Which keyword makes a function?", ["fun", "def", "make"], 1),
    Question("What is 10 // 3?", ["3", "3.33", "4"], 0),
]

Quiz(questions).run()
