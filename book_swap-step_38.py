# === Stage 38: Рекомендации ===
# Project: BookSwap
from datetime import datetime


def next_action_suggestion(data, now=None):
    """Recommend the next action based on the current state of the data.

    Inspects shelves, participants, applications and deadlines and returns a
    human readable suggestion describing what the user should do next.
    """
    if now is None:
        now = datetime.now()

    shelves = data.get("shelves", {})
    participants = data.get("participants", {})
    applications = data.get("applications", {})
    deadlines = data.get("deadlines", {})

    overdue = [
        (book, deadline)
        for book, deadline in deadlines.items()
        if now > deadline
    ]

    if overdue:
        names = ", ".join(sorted(book for book, _ in overdue))
        return f"Return the following books now: {names}"

    pending = [
        app for app in applications.values() if app.get("status") == "pending"
    ]

    if pending:
        books = ", ".join(sorted(app.get("book", "unknown") for app in pending))
        return f"Review pending applications for: {books}"

    idle_shelves = [
        shelf
        for shelf, books in shelves.items()
        if not books
    ]

    if idle_shelves:
        return f"Consider posting books on the following shelves: {', '.join(idle_shelves)}"

    active_participants = [
        name for name, info in participants.items() if info.get("active", False)
    ]

    if not active_participants:
        return "No active participants. Encourage members to join BookSwap."

    return "Everything looks up to date. Enjoy browsing and swapping books."
