# === Stage 86: Демонстрационный сценарий ===
# Project: BookSwap
def demo():
    """Show the main BookSwap scenario with books and requests."""
    from entities.book import Book
    from entities.request import Request
    from services.library import Library

    library = Library()

    alice = library.register_user("Alice")
    bob = library.register_user("Bob")

    alice.bookshelf.add(Book("The Hobbit", "Tolkien", alice))
    bob.bookshelf.add(Book("Dune", "Herbert", bob))

    print("Alice's shelf:", alice.bookshelf)
    print("Bob's shelf:", bob.bookshelf)

    print("Alice requests 'Dune' from Bob...")
    request = alice.request_book("Dune", bob)
    print("Created request:", request)

    library.approve_request(request)
    print("Request approved:", request)

    library.execute_request(request)
    print("After exchange:")
    print("Alice's shelf:", alice.bookshelf)
    print("Bob's shelf:", bob.bookshelf)

    print("Alice's deadlines:")
    for deadline in alice.deadlines:
        print("  ", deadline)

    print("Bob's deadlines:")
    for deadline in bob.deadlines:
        print("  ", deadline)

    print("Done.")

if __name__ == "__main__":
    demo()
