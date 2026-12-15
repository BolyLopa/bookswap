# === Stage 58: Подкоманды argparse ===
# Project: BookSwap
import argparse
import sys


def add_book_command(args):
    book = Book(args.title, args.author, owner=args.owner, state=BookState.NEW)
    print(f"Book added: {book}")


def list_books_command(args):
    for book in args.books:
        print(book)


def show_book_command(args):
    book = Book(args.title, args.author, owner=args.owner, state=BookState.NEW)
    print(book)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="bookswap",
        description="Exchange books: shelves, participants, requests and deadlines.",
    )
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new book to a shelf")
    add_parser.add_argument("title", help="Book title")
    add_parser.add_argument("author", help="Book author")
    add_parser.add_argument("--owner", default="unknown", help="Current owner name")
    add_parser.add_argument(
        "--state",
        default="new",
        choices=["new", "shared", "reserved"],
        help="Initial shelf state of the book",
    )
    add_parser.set_defaults(func=add_book_command)

    list_parser = subparsers.add_parser("list", help="List all books on a shelf")
    list_parser.add_argument("shelf", help="Shelf identifier")
    list_parser.set_defaults(func=list_books_command)

    show_parser = subparsers.add_parser("show", help="Show details of a book")
    show_parser.add_argument("title", help="Book title")
    show_parser.add_argument("author", help="Book author")
    show_parser.add_argument("--owner", default="unknown", help="Current owner name")
    show_parser.set_defaults(func=show_book_command)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
