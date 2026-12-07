# === Stage 44: Загрузка из файла ===
# Project: BookSwap
import json
from pathlib import Path


class ShelveStateError(Exception):
    """Raised when shelve state cannot be loaded from the file."""


def load_shelve_state(path):
    """Load shelve state mapping book title to its state string.

    Returns an empty dictionary if the file is missing or empty.

    Args:
        path: Path to the JSON file describing shelve states.

    Raises:
        ShelveStateError: If the file exists but contains invalid data.
    """
    path = Path(path)
    if not path.exists():
        return {}

    try:
        raw = path.read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise ShelveStateError("Cannot read shelve state file: {}".format(exc)) from exc

    if not raw:
        return {}

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ShelveStateError("Invalid JSON in shelve state file: {}".format(exc)) from exc

    if not isinstance(data, dict):
        raise ShelveStateError("Shelve state file must contain a JSON object")

    result = {}
    for title, state in data.items():
        if not isinstance(title, str) or not isinstance(state, str):
            raise ShelveStateError("Shelve state values must be title-to-string mappings")
        result[title] = state

    return result


def save_shelve_state(path, states):
    """Persist shelve state mapping book title to its state string.

    The file is created only when there is at least one entry.

    Args:
        path: Path to the JSON file to write.
        states: Mapping of book title to state string.
    """
    path = Path(path)
    if not states:
        return

    try:
        path.write_text(json.dumps(states, indent=2, ensure_ascii=False), encoding="utf-8")
    except OSError as exc:
        raise ShelveStateError("Cannot write shelve state file: {}".format(exc)) from exc
