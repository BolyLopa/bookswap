# === Stage 37: Что требует внимания ===
# Project: BookSwap
"""BookSwap stage 37: attention summary.

Collects records that need attention: overdue swaps, stuck swaps, and
incomplete book records. Self-contained module using only the standard
library.
"""

from datetime import date


OVERDUE_DAYS = 14
REQUIRED_BOOK_FIELDS = ("title", "author", "owner", "status")


def is_overdue(request, today):
    """Return True when a swap has passed its deadline."""
    deadline = request.get("deadline")
    if deadline is None:
        return False
    try:
        return today > date.fromisoformat(str(deadline))
    except ValueError:
        return False


def is_stuck(request):
    """Return True when a swap waits on both sides without progress."""
    waiting_on = request.get("waiting_on")
    if not waiting_on:
        return False
    return set(waiting_on) == {"giver", "receiver"}


def is_incomplete(book):
    """Return True when a book record is missing required fields."""
    return any(book.get(field) in (None, "") for field in REQUIRED_BOOK_FIELDS)


def attention_summary(books, requests, today):
    """Summarize books and requests that require attention.

    Returns a dict with three lists: overdue requests, stuck requests,
    and incomplete books.
    """
    overdue = []
    stuck = []
    incomplete = []

    for request in requests:
        if is_overdue(request, today):
            overdue.append(request)
        if is_stuck(request):
            stuck.append(request)

    for book in books:
        if is_incomplete(book):
            incomplete.append(book)

    return {
        "overdue": overdue,
        "stuck": stuck,
        "incomplete": incomplete,
    }
