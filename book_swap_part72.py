# === Stage 72: Тесты запросов ===
# Project: BookSwap
from datetime import datetime


def filter_by_status(items, status):
    return [item for item in items if item["status"] == status]


def sort_by_date(items, key="due_date", reverse=False):
    return sorted(items, key=lambda item: item.get(key, datetime.max), reverse=reverse)


def sort_by_title(items, reverse=False):
    return sorted(items, key=lambda item: item.get("title", "").lower(), reverse=reverse)


def search_by_title(items, query):
    query = query.lower()
    return [item for item in items if query in item.get("title", "").lower()]


def search_by_author(items, query):
    query = query.lower()
    return [item for item in items if query in item.get("author", "").lower()]


def search_by_owner(items, query):
    query = query.lower()
    return [item for item in items if query in item.get("owner", "").lower()]


def filter_and_search(items, status=None, query=None, sort_key="due_date", reverse=False):
    result = items
    if status is not None:
        result = filter_by_status(result, status)
    if query is not None:
        result = search_by_title(result, query)
    return sort_by_date(result, key=sort_key, reverse=reverse)
