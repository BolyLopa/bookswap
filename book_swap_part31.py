# === Stage 31: Прогноз сроков ===
# Project: BookSwap
"""BookSwap: predict the next due date for a book based on previous intervals.

This module is self-contained. It imports only from the standard library and
defines a small helper used to forecast the next deadline of a book from its
history of past exchange intervals.
"""

from datetime import date, timedelta


def _parse_interval(text):
    """Convert a textual interval like '14d', '3 weeks' or '2 months' to days.

    Recognises the suffixes ``d`` (days), ``w`` (weeks) and ``mo`` (months).
    A bare number is treated as days. Returns ``None`` when the text cannot be
    interpreted.
    """
    text = text.strip().lower()
    if not text:
        return None
    try:
        if text.endswith("mo"):
            return int(text[:-2]) * 30
        if text.endswith("w"):
            return int(text[:-1]) * 7
        if text.endswith("d"):
            return int(text[:-1])
        return int(text)
    except ValueError:
        return None


def predict_next_due(book, reference_date):
    """Forecast the next due date for *book* as of *reference_date*.

    *book* must expose ``last_due_date`` (a ``date`` or ``None``) and
    ``interval_history`` (an iterable of interval strings, most recent first).
    When no history is available the book is expected to be due now, so the
    prediction is *reference_date* itself. Otherwise the most recent interval
    is used to step forward from the last due date.
    """
    history = list(book.interval_history or [])
    if not history:
        return reference_date
    days = _parse_interval(history[0])
    if days is None:
        return reference_date
    last = book.last_due_date
    if last is None:
        return reference_date
    return last + timedelta(days=days)


if __name__ == "__main__":
    sample = type("Book", (), {
        "last_due_date": date(2024, 1, 15),
        "interval_history": ["3 weeks", "2 weeks", "10d"],
    })()
    forecast = predict_next_due(sample, date(2024, 1, 20))
    print("predicted next due:", forecast)
