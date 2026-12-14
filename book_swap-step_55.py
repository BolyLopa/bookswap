# === Stage 55: Разбор чисел и дат ===
# Project: BookSwap
from datetime import date


class ValueError(Exception):
    """Raised when a string cannot be parsed into a number or a date."""


def parse_int(text):
    """Return an int parsed from text, raising ValueError on failure."""
    try:
        return int(text)
    except (TypeError, ValueError):
        raise ValueError(f"Cannot parse '{text}' as an int")


def parse_float(text):
    """Return a float parsed from text, raising ValueError on failure."""
    try:
        return float(text)
    except (TypeError, ValueError):
        raise ValueError(f"Cannot parse '{text}' as a float")


def parse_date(text):
    """Return a date parsed from text, raising ValueError on failure."""
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        raise ValueError(f"Cannot parse '{text}' as a date")
