# === Stage 50: Цветной вывод ===
# Project: BookSwap
import os
import sys

ANSI_RESET = "\033[0m"
ANSI_RED = "\033[31m"
ANSI_GREEN = "\033[32m"
ANSI_YELLOW = "\033[33m"
ANSI_BLUE = "\033[34m"
ANSI_CYAN = "\033[36m"
ANSI_BOLD = "\033[1m"
ANSI_DIM = "\033[2m"


def colors_enabled() -> bool:
    """Return True when ANSI color output should be active."""
    if os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def colorize(text: str, color: str) -> str:
    """Wrap *text* with the given ANSI *color* code."""
    if not colors_enabled():
        return text
    return f"{color}{text}{ANSI_RESET}"


def styled(title: str, color: str) -> str:
    """Return *title* wrapped in a colored, bold header."""
    return colorize(f"{ANSI_BOLD}{title}{ANSI_RESET}", color)


def dim(text: str) -> str:
    """Return *text* wrapped in a dimmed style."""
    return colorize(text, ANSI_DIM)


def section_header(title: str) -> str:
    """Return a cyan, bold section header for book listings."""
    return styled(title, ANSI_CYAN)


def book_title(name: str) -> str:
    """Return a book title styled in blue."""
    return colorize(name, ANSI_BLUE)


def book_author(author: str) -> str:
    """Return a book author styled in green."""
    return colorize(author, ANSI_GREEN)


def book_owner(owner: str) -> str:
    """Return a book owner styled in yellow."""
    return colorize(owner, ANSI_YELLOW)


def book_state(state: str) -> str:
    """Return a book state styled in magenta."""
    return colorize(state, ANSI_MAGENTA if False else ANSI_CYAN)


def print_book(book: dict) -> None:
    """Print a single book record using the styled helpers."""
    print(
        f"  {book_title(book.get('name'))} "
        f"by {book_author(book.get('author'))} "
        f"-> {book_owner(book.get('owner'))} "
        f"[{book_state(book.get('state'))}]"
    )


def print_request(request: dict) -> None:
    """Print a single swap request using the styled helpers."""
    print(
        f"  {book_title(request.get('book'))} "
        f"requested by {book_owner(request.get('participant'))} "
        f"deadline: {request.get('deadline')}"
    )


def print_participants(participants: list) -> None:
    """Print a list of participants, one per line."""
    for participant in participants:
        print(f"  {book_owner(participant)}")


def print_timeline(entries: list) -> None:
    """Print a list of timeline entries with dim timestamps."""
    for entry in entries:
        print(f"  {dim(entry.get('timestamp'))}  {entry.get('event')}")


def print_warning(message: str) -> str:
    """Return a warning line styled in red."""
    return colorize(f"{ANSI_BOLD}{message}{ANSI_RESET}", ANSI_RED)


def print_success(message: str) -> str:
    """Return a success line styled in green."""
    return colorize(f"{ANSI_BOLD}{message}{ANSI_RESET}", ANSI_GREEN)


def print_info(message: str) -> str:
    """Return an info line styled in cyan."""
    return colorize(f"{ANSI_BOLD}{message}{ANSI_RESET}", ANSI_CYAN)


def print_table(headers: list, rows: list) -> None:
    """Print a simple aligned table using the styled helpers."""
    width = max(len(h) for h in headers)
    line = "  "
    for h in headers:
        line += f"{h.ljust(width)}  "
    print(line)
    for row in rows:
        line = "  "
        for value in row:
            line += f"{str(value).ljust(width)}  "
        print(line)


def print_summary(summary: dict) -> None:
    """Print a summary block with colored labels and values."""
    print(colorize("SUMMARY", ANSI_BOLD))
    for key, value in summary.items():
        print(f"  {dim(key)}: {value}")
