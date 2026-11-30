# === Stage 29: Текстовая гистограмма ===
# Project: BookSwap
"""BookSwap: Owner distribution histogram in plain ASCII blocks.

This module is self-contained and depends only on the standard library.
It renders a text histogram of how many books each owner holds, using
block characters as the vertical scale.
"""

from collections import Counter
from typing import Dict, List


BLOCK = "█"
SPACE = " "


def count_owners(books: List[dict]) -> Counter:
    """Return a mapping of owner name to the number of books they hold."""
    owners: Counter = Counter()
    for book in books:
        owner = book.get("owner", "<unknown>")
        owners[owner] += 1
    return owners


def build_histogram(owners: Counter, bar_width: int = 20) -> str:
    """Build a text histogram as a list of 'label: blocks' rows.

    The tallest owner defines the scale so every bar fits within
    ``bar_width`` block characters.
    """
    if not owners:
        return [f"{'owner':<20} | {BLOCK * bar_width}"]

    max_count = max(owners.values())
    if max_count == 0:
        return [f"{'owner':<20} | {BLOCK * bar_width}"]

    rows: List[str] = []
    for owner, count in sorted(owners.items(), key=lambda item: (-item[1], item[0])):
        filled = int((count / max_count) * bar_width)
        label = f"{owner:<20}"
        rows.append(f"{label} | {BLOCK * filled}")
    return rows


def render_owner_histogram(books: List[dict], bar_width: int = 20) -> str:
    """Render the owner distribution histogram as a single text block.

    Parameters
    ----------
    books:
        A list of book dictionaries. Each book must contain an ``owner``
        key holding the owner's name.
    bar_width:
        Maximum number of block characters used for the tallest owner.

    Returns
    -------
    str
        A newline-separated text representation of the histogram.
    """
    owners = count_owners(books)
    rows = build_histogram(owners, bar_width=bar_width)
    return "\n".join(rows)
