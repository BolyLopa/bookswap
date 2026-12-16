# === Stage 61: Подсказки команд ===
# Project: BookSwap
"""BookSwap command hint: suggest likely commands for misspelled input."""

import difflib
from typing import List, Tuple

COMMANDS: Tuple[str, ...] = (
    "add",
    "shelf",
    "books",
    "list",
    "swap",
    "request",
    "status",
    "participants",
    "claim",
    "cancel",
    "due",
    "history",
    "help",
    "quit",
    "exit",
)

HINT_TEMPLATE = "Did you mean: {choices}"


def find_similar(query: str, candidates: Tuple[str, ...], cutoff: float = 0.6) -> List[str]:
    """Return the closest matching commands to a possibly misspelled query."""
    if not query:
        return []
    matches = difflib.get_close_matches(query, list(candidates), n=3, cutoff=cutoff)
    return sorted(set(matches))


def print_hint(query: str) -> None:
    """Print a hint for a command that was not recognized."""
    suggestions = find_similar(query)
    if suggestions:
        print(HINT_TEMPLATE.format(choices=", ".join(suggestions)))
    else:
        print("No matching command found. Type 'help' for a list of commands.")
