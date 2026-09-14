"""Appendix A: Solutions to the Exercises
15.7.2 Library

Example from "Python from Absolute Zero".
"""

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def __str__(self):
        mark = "available" if self.available else "on loan"
        return f"{self.title} by {self.author} ({mark})"


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow(self, title):
        book = self.find(title)
        if book is None:
            return "No such book."
        if not book.available:
            return "Already on loan."
        book.available = False
        return f"Enjoy {book.title}!"

    def return_book(self, title):
        book = self.find(title)
        if book is not None:
            book.available = True

    def show_available(self):
        for book in self.books:
            if book.available:
                print(" ", book)


lib = Library()
lib.add(Book("Dune", "Frank Herbert"))
lib.add(Book("Hyperion", "Dan Simmons"))
print(lib.borrow("dune"))
print(lib.borrow("dune"))
lib.show_available()
