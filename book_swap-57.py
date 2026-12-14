# === Stage 57: Интерактивное меню ===
# Project: BookSwap
from bookswap.book_entity import Book
from bookswap.command_registry import CommandRegistry


def book_menu(book):
    registry = CommandRegistry()

    def get_books():
        for b in book.shelf:
            print(f"{b.id} | {b.title} | {b.author} | {b.owner} | {b.condition}")

    def get_book():
        print("Enter book id:")
        book_id = input()
        for b in book.shelf:
            if b.id == book_id:
                print(f"{b.title} by {b.author}, owner: {b.owner}, condition: {b.condition}")
                return b
        print(f"Book {book_id} not found")

    def add_book():
        print("Enter title:")
        title = input()
        print("Enter author:")
        author = input()
        print("Enter owner:")
        owner = input()
        print("Enter condition:")
        condition = input()
        new_book = Book(book_id=title, title=title, author=author, owner=owner, condition=condition)
        book.shelf.append(new_book)
        print(f"Book {new_book.id} added")

    def remove_book():
        print("Enter book id:")
        book_id = input()
        for i, b in enumerate(book.shelf):
            if b.id == book_id:
                book.shelf.pop(i)
                print(f"Book {book_id} removed")
                return
        print(f"Book {book_id} not found")

    def update_owner():
        print("Enter book id:")
        book_id = input()
        print("Enter new owner:")
        owner = input()
        for b in book.shelf:
            if b.id == book_id:
                b.owner = owner
                print(f"Owner of {book_id} updated to {owner}")
                return
        print(f"Book {book_id} not found")

    def update_condition():
        print("Enter book id:")
        book_id = input()
        print("Enter new condition:")
        condition = input()
        for b in book.shelf:
            if b.id == book_id:
                b.condition = condition
                print(f"Condition of {book_id} updated to {condition}")
                return
        print(f"Book {book_id} not found")

    def quit_menu():
        print("Exiting book menu")

    registry.register("list", get_books)
    registry.register("show", get_book)
    registry.register("add", add_book)
    registry.register("remove", remove_book)
    registry.register("update_owner", update_owner)
    registry.register("update_condition", update_condition)
    registry.register("quit", quit_menu)

    while True:
        print("Book menu commands: list, show, add, remove, update_owner, update_condition, quit")
        command = input("Enter command: ").strip().lower()
        if command in registry.commands:
            registry.commands[command]()
        elif command == "help":
            print("Available commands: list, show, add, remove, update_owner, update_condition, quit")
        elif command == "exit":
            print("Exiting application")
            break
        else:
            print("Unknown command")


if __name__ == "__main__":
    book = Book(title="Sample", author="Sample", owner="Sample", condition="Good")
    book_menu(book)
