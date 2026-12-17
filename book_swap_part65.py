# === Stage 65: Пошаговый ввод ===
# Project: BookSwap
from typing import List, Dict, Optional


class Book:
    def __init__(self, title: str, author: str, owner: str, condition: str):
        self.title = title
        self.author = author
        self.owner = owner
        self.condition = condition

    def __repr__(self):
        return (
            f"Book(title={self.title!r}, "
            f"author={self.author!r}, "
            f"owner={self.owner!r}, "
            f"condition={self.condition!r})"
        )


VALID_CONDITIONS = ["new", "good", "fair", "poor"]


def prompt_nonempty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Try again.")


def prompt_choice(prompt: str, options: List[str]) -> str:
    while True:
        value = input(prompt).strip().lower()
        if value in options:
            return value
        print(f"Please choose one of: {', '.join(options)}.")


def prompt_owner() -> str:
    return prompt_nonempty("Owner name: ")


def prompt_title() -> str:
    return prompt_nonempty("Book title: ")


def prompt_author() -> str:
    return prompt_nonempty("Author name: ")


def prompt_condition() -> str:
    return prompt_choice("Condition [new, good, fair, poor]: ", VALID_CONDITIONS)


def register_book(books: Dict[str, Book], owner: str) -> Optional[Book]:
    while True:
        try:
            title = prompt_title()
            author = prompt_author()
            condition = prompt_condition()
            existing = books.get(title.lower())
            if existing:
                print(f"Book '{title}' already exists. Try another title.")
                continue
            book = Book(title, author, owner, condition)
            books[title.lower()] = book
            print(f"Book '{title}' registered under owner '{owner}'.")
            return book
        except (EOFError, KeyboardInterrupt):
            print("\nRegistration cancelled.")
            return None
