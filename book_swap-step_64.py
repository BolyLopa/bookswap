# === Stage 64: Шаблоны записей ===
# Project: BookSwap
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Book:
    """A book entity with title, author, owner, and condition."""
    title: str
    author: str
    owner: str = "unknown"
    condition: str = "new"

    def summary(self) -> str:
        return f"{self.title} by {self.author} (owner: {self.owner}, condition: {self.condition})"


def make_book(title: str, author: str, owner: str = "unknown", condition: str = "new") -> Book:
    """Factory function for quickly creating a Book instance."""
    return Book(title=title, author=author, owner=owner, condition=condition)


def make_book_with_condition(title: str, author: str, owner: str = "unknown", condition: str = "used") -> Book:
    """Customized factory overriding the default condition field to 'used'."""
    return Book(title=title, author=author, owner=owner, condition=condition)


def make_book_collection(count: int, author: str, owner: str = "unknown") -> list[Book]:
    """Create a collection of books with sequential titles."""
    books: list[Book] = []
    for index in range(1, count + 1):
        title = f"{author} - Book {index}"
        books.append(make_book(title=title, author=author, owner=owner))
    return books


class BookFactory:
    """Factory class supporting field overriding via keyword arguments."""

    def create(self, **overrides: Any) -> Book:
        defaults = {
            "title": "Untitled",
            "author": "Anonymous",
            "owner": "unknown",
            "condition": "new",
        }
        merged = {**defaults, **overrides}
        return Book(**merged)

    def create_used(self, title: str, author: str, owner: str = "unknown") -> Book:
        return self.create(title=title, author=author, owner=owner, condition="used")


def demonstrate() -> None:
    simple = make_book("The Hobbit", "Tolkien")
    print(simple.summary())

    customized = make_book_with_condition("1984", "Orwell", owner="alice")
    print(customized.summary())

    collection = make_book_collection(3, "Asimov")
    for book in collection:
        print(book.summary())

    factory = BookFactory()
    factory_book = factory.create(title="Dune", author="Herbert", owner="bob")
    print(factory_book.summary())

    used = factory.create_used(title="Neuromancer", author="Gibson")
    print(used.summary())


if __name__ == "__main__":
    demonstrate()
