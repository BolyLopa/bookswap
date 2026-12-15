# === Stage 60: Режим dry-run ===
# Project: BookSwap
import argparse
import datetime


def now_iso():
    return datetime.datetime.now().isoformat(timespec="seconds")


def parse_date(value):
    try:
        return datetime.datetime.fromisoformat(value).date()
    except ValueError:
        raise SystemExit(f"invalid date '{value}', expected YYYY-MM-DD")


class DryRun:
    def __init__(self, enabled):
        self.enabled = enabled

    def record(self, verb, entity, changes):
        if not self.enabled:
            return
        parts = [verb, entity]
        if changes:
            joined = ", ".join(f"{key}={value}" for key, value in changes.items())
            parts.append(joined)
        print(" ".join(parts))


def apply_with_dry_run(fn, *args, dry_run=None):
    if dry_run is None:
        dry_run = DryRun(False)
    if not dry_run.enabled:
        return fn(*args)
    changes = {}
    try:
        result = fn(*args)
    except Exception as error:
        dry_run.record("ERROR", f"{fn.__name__}({', '.join(repr(a) for a in args)})", {"error": str(error)})
        raise
    for arg, value in zip(args, (getattr(arg, "changes", {}) for arg in _iteratables(args))):
        if value:
            changes[f"{type(arg).__name__}.changes"] = value
    dry_run.record("would", _describe(fn), changes)
    return result


def _iteratables(args):
    for arg in args:
        if isinstance(arg, dict):
            yield arg
        elif hasattr(arg, "as_dict"):
            yield arg.as_dict()
        else:
            yield arg


def _describe(fn):
    name = getattr(fn, "__name__", str(fn))
    return name.replace("_with_dry_run", "")
