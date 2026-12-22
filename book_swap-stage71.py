# === Stage 71: Тесты основных операций ===
# Project: BookSwap
import unittest


class Book:
    def __init__(self, title, author, owner, status="available"):
        self.title = title
        self.author = author
        self.owner = owner
        self.status = status

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, owner={self.owner!r}, status={self.status!r})"


class BookTest(unittest.TestCase):
    def test_create_book(self):
        book = Book("1984", "George Orwell", "alice")
        self.assertEqual(book.title, "1984")
        self.assertEqual(book.author, "George Orwell")
        self.assertEqual(book.owner, "alice")
        self.assertEqual(book.status, "available")

    def test_custom_status(self):
        book = Book("Dune", "Frank Herbert", "bob", status="reserved")
        self.assertEqual(book.status, "reserved")

    def test_repr(self):
        book = Book("Clean Code", "Robert C. Martin", "carol")
        self.assertEqual(repr(book), "Book(title='Clean Code', author='Robert C. Martin', owner='carol', status='available')")


if __name__ == "__main__":
    unittest.main()
