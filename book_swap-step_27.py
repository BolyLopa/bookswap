# === Stage 27: Серии по дням ===
# Project: BookSwap
def compute_activity_series(actions):
    """Group consecutive-day actions into series.

    Each action is a tuple (book_id, day). Consecutive actions
    (days differing by exactly one) are grouped together.
    """
    actions = sorted(actions, key=lambda item: item[1])
    series = []
    current_series = []

    for book_id, day in actions:
        if not current_series or day - current_series[-1][1] == 1:
            current_series.append((book_id, day))
        else:
            series.append(current_series)
            current_series = [(book_id, day)]

    if current_series:
        series.append(current_series)

    return series


def series_summary(series):
    """Return a readable summary of activity series."""
    lines = []
    for index, current_series in enumerate(series, start=1):
        days = [day for _, day in current_series]
        line = f"Series {index}: {len(current_series)} actions, "
        line += f"days {days[0]}-{days[-1]}, book_ids {current_series[0][0]}..."
        lines.append(line)
    return "\n".join(lines)


def find_longest_series(series):
    """Return the series with the most actions."""
    return max(series, key=len) if series else None


def longest_series_length(series):
    """Return the length of the longest series."""
    return max((len(s) for s in series), default=0)


def total_series_count(series):
    """Return the total number of series."""
    return len(series)


def series_by_book(series):
    """Group series by book_id."""
    grouped = {}
    for current_series in series:
        for book_id, _ in current_series:
            grouped.setdefault(book_id, []).append(current_series)
    return grouped


def consecutive_series_count(series):
    """Count series that span at least three consecutive days."""
    return sum(1 for current_series in series if len(set(day for _, day in current_series)) >= 3)
