# === Stage 73: Тесты граничных случаев ===
# Project: BookSwap
import datetime


def is_valid_date(value):
    if not isinstance(value, str):
        return False
    value = value.strip()
    if not value:
        return False
    try:
        datetime.datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_date_range(value):
    if not isinstance(value, str):
        return False
    parts = value.split("-")
    if len(parts) != 2:
        return False
    if not is_valid_date(parts[0]) or not is_valid_date(parts[1]):
        return False
    start = datetime.datetime.strptime(parts[0].strip(), "%Y-%m-%d").date()
    end = datetime.datetime.strptime(parts[1].strip(), "%Y-%m-%d").date()
    return start <= end


def clean_string(value):
    if value is None:
        return ""
    text = str(value)
    if len(text) > 100000:
        return text[:100000]
    return text.strip()


def normalize_title(title):
    cleaned = clean_string(title)
    if not cleaned:
        raise ValueError("Title must not be empty")
    return cleaned


def normalize_author(author):
    cleaned = clean_string(author)
    if not cleaned:
        raise ValueError("Author must not be empty")
    return cleaned


def normalize_owner(owner):
    cleaned = clean_string(owner)
    if not cleaned:
        raise ValueError("Owner must not be empty")
    return cleaned


def is_valid_state(state):
    valid_states = ["available", "borrowed", "in_exchange", "damaged", "returned"]
    return state.strip() in valid_states


def validate_expiration(value):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("Expiration date must be a string")
    normalized = value.strip()
    if not normalized:
        raise ValueError("Expiration date must not be empty")
    if not is_valid_date_range(normalized):
        raise ValueError("Invalid expiration date range")
    return normalized


def parse_book(title, author, owner, state):
    if not title:
        raise ValueError("Title is required")
    if not author:
        raise ValueError("Author is required")
    if not owner:
        raise ValueError("Owner is required")
    if not is_valid_state(state):
        raise ValueError("Invalid book state")
    return {
        "title": normalize_title(title),
        "author": normalize_author(author),
        "owner": normalize_owner(owner),
        "state": state.strip().lower(),
    }


def parse_application(title, owner, expiration):
    if not title:
        raise ValueError("Title is required")
    if not owner:
        raise ValueError("Owner is required")
    if expiration is not None:
        expiration = validate_expiration(expiration)
    return {
        "title": normalize_title(title),
        "owner": normalize_owner(owner),
        "expiration": expiration,
    }
