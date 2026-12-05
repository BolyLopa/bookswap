# === Stage 40: Импорт из JSON ===
# Project: BookSwap
import json
import copy


def _coerce_bool(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes", "y", "t")
    if value is None:
        return False
    return bool(value)


def _coerce_int(value):
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    if isinstance(value, str):
        return int(value.strip())
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return None


def _normalize_book(raw):
    if not isinstance(raw, dict):
        return None, "record must be an object"

    title = raw.get("title")
    author = raw.get("author")
    owner = raw.get("owner")
    status = raw.get("status", "available")
    if title is None or not isinstance(title, str) or title.strip() == "":
        return None, "record is missing a valid title"
    if author is None or not isinstance(author, str) or author.strip() == "":
        return None, "record is missing a valid author"
    if owner is None or not isinstance(owner, str) or owner.strip() == "":
        return None, "record is missing a valid owner"
    if status not in ("available", "borrowed"):
        return None, "record has invalid status"

    return {
        "title": title.strip(),
        "author": author.strip(),
        "owner": owner.strip(),
        "status": status,
    }, None


def _normalize_request(raw):
    if not isinstance(raw, dict):
        return None, "record must be an object"
    book = raw.get("book")
    if not isinstance(book, dict):
        return None, "record is missing a book object"
    normalized_book, error = _normalize_book(book)
    if error is not None:
        return None, "record has an invalid book: " + error
    requester = raw.get("requester")
    if requester is None or not isinstance(requester, str) or requester.strip() == "":
        return None, "record is missing a valid requester"
    deadline = raw.get("deadline")
    deadline = _coerce_int(deadline)
    if deadline is None:
        return None, "record has an invalid deadline"
    return {
        "book": normalized_book,
        "requester": requester.strip(),
        "deadline": deadline,
    }, None


def import_books_from_json(json_string):
    records = _parse_records(json_string, "books")
    return records


def import_requests_from_json(json_string):
    records = _parse_records(json_string, "requests")
    return records


def _parse_records(json_string, kind):
    accepted = []
    rejected = []
    try:
        parsed = json.loads(json_string)
    except (ValueError, TypeError) as exc:
        rejected.append({"error": "invalid json: " + str(exc)})
        return accepted, rejected

    if not isinstance(parsed, list):
        rejected.append({"error": "expected a list of records"})
        return accepted, rejected

    for index, raw in enumerate(parsed):
        try:
            if kind == "books":
                normalized, error = _normalize_book(raw)
            else:
                normalized, error = _normalize_request(raw)
            if error is not None:
                rejected.append({"index": index, "error": error})
            else:
                accepted.append(normalized)
        except (KeyError, TypeError) as exc:
            rejected.append({"index": index, "error": "processing error: " + str(exc)})

    return accepted, rejected
