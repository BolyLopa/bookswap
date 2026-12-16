# === Stage 62: Алиасы команд ===
# Project: BookSwap
def add_alias(command_registry, alias, full_command):
    command_registry[alias] = full_command


def add_abbreviation(bookshelf, participant, abbreviation, book_title):
    for book in list(bookshelf.books):
        if (book.title.lower() == abbreviation.lower() or
                book.title.lower().startswith(abbreviation.lower())) and \
                book.owner == participant:
            bookshelf.remove(book)
            return True
    return False


def apply_aliases(command_registry, bookshelf, participants, raw_line):
    for alias, full_command in list(command_registry.items()):
        if alias in raw_line:
            return full_command(bookshelf, participants,
                               raw_line.replace(alias, ""))
    return None


def parse_short_command(command_registry, bookshelf, participants,
                        raw_line):
    command = raw_line.strip().lower()
    if command in command_registry:
        return command_registry[command](bookshelf, participants)
    return None


if __name__ == "__main__":
    registry = {"add": "add book", "remove": "remove book"}
    aliases = dict(registry)
    add_alias(aliases, "rm", "remove book")
    print(aliases["rm"])
    print(apply_aliases(aliases, None, None, "add"))
