# === Stage 34: Ключевые метрики ===
# Project: BookSwap
from datetime import datetime


def compute_project_metrics(participants, shelves, requests):
    """Compute and return key project metrics from the given data.

    Counts total participants, books on shelves, and pending requests,
    and derives a few derived indicators such as the average number of
    books per participant and the request-to-book ratio.
    """
    total_participants = len(participants)
    total_books = sum(len(shelf) for shelf in shelves)
    total_requests = len(requests)

    active_participants = sum(
        1 for shelf in shelves if shelf and shelf[0].get("owner")
    )

    books_per_participant = (
        total_books / total_participants if total_participants else 0.0
    )
    request_per_book = total_requests / total_books if total_books else 0.0

    metrics = {
        "total_participants": total_participants,
        "active_participants": active_participants,
        "total_books": total_books,
        "total_requests": total_requests,
        "books_per_participant": round(books_per_participant, 2),
        "request_per_book": round(request_per_book, 2),
        "generated_at": datetime.now().isoformat(timespec="seconds"),
    }
    return metrics


def format_metrics_report(metrics):
    """Return a neatly formatted multi-line report of the metrics."""
    lines = [
        "BookSwap Project Report",
        "=======================",
        f"Total participants : {metrics['total_participants']}",
        f"Active participants: {metrics['active_participants']}",
        f"Total books        : {metrics['total_books']}",
        f"Total requests     : {metrics['total_requests']}",
        f"Books per participant: {metrics['books_per_participant']}",
        f"Requests per book   : {metrics['request_per_book']}",
        f"Generated at        : {metrics['generated_at']}",
        "",
        "-----------------------",
    ]
    return "\n".join(lines)


def print_metrics_report(metrics):
    """Print the formatted metrics report to the console."""
    print(format_metrics_report(metrics))
