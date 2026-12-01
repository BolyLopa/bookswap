# === Stage 33: Календарная сетка ===
# Project: BookSwap
# stage33.py — Calendar grid view of applications
# BookSwap Stage 33: render application requests onto a monthly calendar grid.

from calendar import monthcalendar
from datetime import date


class Application:
    """A single book-swap request tied to a calendar date."""

    def __init__(self, request_id, title, date, status):
        self.request_id = request_id
        self.title = title
        self.date = date
        self.status = status

    def day_key(self):
        return self.date.weekday()

    def day_index(self):
        return self.date.day - 1


def render_month_grid(year, month, applications):
    """Return a text grid for the given month.

    Each row holds up to seven day cells (Monday..Sunday).
    Applications are drawn as [REQ id] title.
    """
    grid = monthcalendar(year, month)
    lines = []

    header = "   ".join(f"{d:2}" for d in range(1, 8))
    lines.append(header)

    for week in grid:
        row = []
        for day_number in week:
            if day_number == 0:
                row.append("   ")
            else:
                row.append(f"{day_number:2}")
        lines.append("   ".join(row))

    for application in applications:
        day = application.day_index()
        weekday = application.day_key()
        column = min(weekday, len(lines) - 1)
        target = lines[column]
        marker = f"[{application.request_id}] {application.title} ({application.status})"
        if len(target) + len(marker) + 2 <= 84:
            lines[column] = target + "  " + marker

    return "\n".join(lines)
