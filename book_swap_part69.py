# === Stage 69: Повторяющиеся напоминания ===
# Project: BookSwap
from datetime import date, timedelta

def normalize_interval(days: int, weeks: int, months: int) -> tuple[int, int, int]:
    if days < 0 or weeks < 0 or months < 0:
        raise ValueError("interval components must be non-negative")
    if days and weeks and months:
        raise ValueError("only one of days, weeks, months may be set")
    return days, weeks, months


def add_months(reference: date, months: int) -> date:
    total = reference.month - 1 + months
    year = reference.year + total // 12
    month = total % 12 + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(reference.day, last_day))


def next_occurrence(reference: date, days: int, weeks: int, months: int) -> date:
    if days and (weeks or months):
        raise ValueError("days cannot be combined with weeks or months")
    if not days and not weeks and not months:
        raise ValueError("at least one interval must be specified")
    if days:
        return reference + timedelta(days=days)
    if weeks:
        return reference + timedelta(weeks=weeks)
    return add_months(reference, months)


def compute_next_reminder(reference: date, interval: tuple[int, int, int]) -> date:
    days, weeks, months = normalize_interval(*interval)
    return next_occurrence(reference, days, weeks, months)


def schedule_reminders(reference: date, frequency: str, interval: tuple[int, int, int]) -> list[date]:
    if frequency not in ("daily", "weekly", "monthly"):
        raise ValueError("frequency must be daily, weekly or monthly")
    mapping = {"daily": (1, 0, 0), "weekly": (0, 1, 0), "monthly": (0, 0, 1)}
    return [compute_next_reminder(reference, mapping[frequency]) for _ in range(interval[0] + interval[1] + interval[2])]
