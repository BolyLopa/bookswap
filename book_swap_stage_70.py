# === Stage 70: Ближайшая неделя ===
# Project: BookSwap
from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import Dict, List, Tuple

Request = Tuple[str, str, date]  # (book_id, applicant_id, deadline)


def _parse_deadline(raw: str) -> date:
    """Turn a flexible deadline string into a date object."""
    cleaned = raw.strip()
    if len(cleaned) >= 10:
        return datetime.strptime(cleaned[:10], "%Y-%m-%d").date()
    return datetime.strptime(cleaned, "%m/%d/%Y").date()


def build_week_schedule(
    requests: List[Request],
    today: date | None = None,
) -> Dict[str, List[Request]]:
    """Group pending swap requests into a rolling 7-day planner.

    Each returned key is a date label ('YYYY-MM-DD'); the value is the list
    of requests whose deadline falls on that day. Requests without a
    parseable deadline are skipped.
    """
    planner: Dict[str, List[Request]] = {}
    if today is None:
        today = date.today()
    horizon = today + timedelta(days=6)
    for book_id, applicant_id, deadline in requests:
        try:
            day = _parse_deadline(deadline)
        except (ValueError, TypeError):
            continue
        if day < today or day > horizon:
            continue
        planner.setdefault(day.isoformat(), []).append(
            (book_id, applicant_id, day.isoformat())
        )
    return planner


def format_week_schedule(
    planner: Dict[str, List[Request]],
    today: date | None = None,
) -> str:
    """Render the week planner as a readable multi-line report."""
    if today is None:
        today = date.today()
    lines: List[str] = []
    lines.append(f"BookSwap — upcoming swap schedule (next 7 days)")
    lines.append(f"From {today.isoformat()} to {today + timedelta(days=6)}.isoformat()")
    lines.append("=" * 52)
    if not planner:
        lines.append("No requests scheduled in the coming week.")
        return "\n".join(lines)
    for day in sorted(planner):
        entries = planner[day]
        header = f"{day}  ({len(entries)} request{'s' if len(entries) != 1 else ''})"
        lines.append(header)
        for book_id, applicant_id, deadline in entries:
            lines.append(f"  - {book_id} -> {applicant_id} (by {deadline})")
        lines.append("-" * 52)
    return "\n".join(lines)
