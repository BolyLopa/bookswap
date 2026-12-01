# === Stage 32: Сравнение периодов ===
# Project: BookSwap
"""BookSwap: compare two time periods by key metrics.

A self-contained module with its own helpers, standard library only.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Period:
    start: date
    end: date

    def days(self) -> int:
        return (self.end - self.start).days


@dataclass(frozen=True)
class BookSwapPeriod:
    """A swap agreement spanning a start date to an end date."""

    book_title: str
    owner: str
    start: date
    end: date

    def span(self) -> Period:
        return Period(self.start, self.end)


def overlap_days(a: BookSwapPeriod, b: BookSwapPeriod) -> int:
    """Return how many days the two swap periods overlap."""
    s = max(a.start, b.start)
    e = min(a.end, b.end)
    if s > e:
        return 0
    return (e - s).days


def compare(a: BookSwapPeriod, b: BookSwapPeriod) -> dict:
    """Compare two swap periods on key metrics.

    Returns a dictionary with the span lengths and the overlap in days.
    """
    return {
        "a_days": a.span().days(),
        "b_days": b.span().days(),
        "overlap_days": overlap_days(a, b),
        "a_longer": a.span().days() > b.span().days(),
        "b_longer": b.span().days() > a.span().days(),
        "equal": a.span().days() == b.span().days(),
    }


if __name__ == "__main__":
    first = BookSwapPeriod("The Hobbit", "Alice", date(2024, 1, 1), date(2024, 3, 1))
    second = BookSwapPeriod("Dune", "Bob", date(2024, 2, 1), date(2024, 4, 1))
    print(compare(first, second))
