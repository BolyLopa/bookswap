# === Stage 28: Топ записей ===
# Project: BookSwap
"""Top-N helper for BookSwap records.

This module exposes a single self-contained helper that returns the
N records with the highest value of a chosen field. It depends only
on the Python standard library and on nothing outside this file.
"""

from typing import Callable, Iterable, List, Sequence, TypeVar

Record = TypeVar("Record")


def top_n_by_field(
    records: Sequence[Record],
    field: str,
    n: int = 5,
) -> List[Record]:
    """Return up to the ``n`` records with the highest ``field`` value.

    Ties are broken by the original order of ``records`` so the result
    stays stable across calls. The input sequence is never modified.
    """

    if n < 0:
        raise ValueError("n must be zero or positive")

    decorated = list(enumerate(records))
    decorated.sort(key=lambda pair: (pair[1].get(field, None), pair[0]), reverse=True)
    return [record for _, record in decorated[:n]]


def top_n_by_index(
    records: Sequence[Record],
    index: Callable[[Record], object],
    n: int = 5,
) -> List[Record]:
    """Return up to the ``n`` records with the highest ``index`` value.

    ``index`` is any callable mapping a record to a comparable value.
    Ties are broken by the original order of ``records``. The input is
    not mutated.
    """

    if n < 0:
        raise ValueError("n must be zero or positive")

    decorated = list(enumerate(records))
    decorated.sort(key=lambda pair: (pair[1], pair[0]), reverse=True)
    return [record for _, record in decorated[:n]]
