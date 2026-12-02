# === Stage 35: Взвешенный рейтинг ===
# Project: BookSwap
"""Weighted book rating module for BookSwap.

Computes a single rating for a book from several indicators using
configurable weights.  Each indicator contributes its value scaled by a
weight; the sum is normalised to the range [0, 100].  Missing indicators
are treated as zero contribution.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, Mapping, Optional


DEFAULT_WEIGHTS: Dict[str, float] = {
    "title": 0.25,
    "author": 0.25,
    "popularity": 0.25,
    "condition": 0.25,
}


@dataclass(frozen=True)
class BookRating:
    """Result of rating a book.

    Attributes:
        title: book title used for reporting.
        indicators: mapping of indicator name to raw value.
        weights: mapping of indicator name to applied weight.
        score: weighted sum.
        rating: weighted sum normalised to [0, 100].
    """

    title: str
    indicators: Mapping[str, float]
    weights: Mapping[str, float]
    score: float = field(init=False)
    rating: float = field(init=False)

    def __post_init__(self) -> None:
        total = sum(
            value * weight
            for name, weight in self.weights.items()
            if name in self.indicators
        )
        self.score = total
        max_possible = sum(self.weights.values())
        self.rating = (total / max_possible) * 100.0 if max_possible else 0.0


def rating(
    title: str,
    indicators: Mapping[str, float],
    weights: Optional[Mapping[str, float]] = None,
) -> BookRating:
    """Compute a weighted rating for a book.

    Args:
        title: human readable book title.
        indicators: measured indicator values for the book.
        weights: optional override weights; defaults to DEFAULT_WEIGHTS.

    Returns:
        A BookRating with weighted score and normalised rating.
    """
    merged: Dict[str, float] = {**DEFAULT_WEIGHTS}
    merged.update(weights or {})
    return BookRating(title=title, indicators=dict(indicators), weights=merged)


def indicators_from_book(book: Mapping[str, object]) -> Dict[str, float]:
    """Extract numeric indicators from a book-like mapping.

    Reads the following keys when present and converts to float:
    "title", "author", "popularity", "condition".  Unknown keys are
    ignored, non-numeric values are skipped.
    """
    values: Dict[str, float] = {}
    for key in ("title", "author", "popularity", "condition"):
        if key in book:
            try:
                values[key] = float(book[key])
            except (TypeError, ValueError):
                continue
    return values


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    """Clamp value to the inclusive range [low, high]."""
    return max(low, min(high, value))


def average_rating(ratings: Iterable[BookRating]) -> float:
    """Return the mean normalised rating of the given ratings."""
    if not ratings:
        return 0.0
    return sum(r.rating for r in ratings) / len(ratings)


def top_books(ratings: Iterable[BookRating], limit: int = 5) -> list[BookRating]:
    """Return the highest rated books, sorted by rating descending."""
    return sorted(ratings, key=lambda r: r.rating, reverse=True)[:limit]


if __name__ == "__main__":
    sample = {
        "title": 8.0,
        "author": 7.0,
        "popularity": 9.0,
        "condition": 6.0,
    }
    result = rating("Sample Book", sample)
    print(f"Score: {result.score:.2f}, Rating: {result.rating:.2f}")
