# === Stage 39: Экспорт в JSON ===
# Project: BookSwap
import json


def serialize_shelf_to_json(shelf):
    """Build a JSON string of a bookshelf with indent and sorted keys."""
    data = {
        "title": shelf["title"],
        "books": [
            {
                "title": book["title"],
                "author": book["author"],
                "owner": book["owner"],
                "condition": book["condition"],
            }
            for book in shelf["books"]
        ],
    }
    return json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)


def serialize_participant_to_json(participant):
    """Build a JSON string of a participant with indent and sorted keys."""
    data = {
        "id": participant["id"],
        "name": participant["name"],
        "bookshelf": participant.get("bookshelf"),
        "requests": participant.get("requests", []),
    }
    return json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)


def serialize_request_to_json(request):
    """Build a JSON string of an exchange request with indent and sorted keys."""
    data = {
        "id": request["id"],
        "from_user": request["from_user"],
        "to_user": request["to_user"],
        "book_title": request["book_title"],
        "status": request["status"],
        "deadline": request.get("deadline"),
    }
    return json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False)


def dump_bookswap_state(books, participants, requests):
    """Assemble the whole BookSwap state into a single JSON string."""
    books_payload = {
        "books": [
            {
                "title": book["title"],
                "author": book["author"],
                "owner": book["owner"],
                "condition": book["condition"],
            }
            for book in books
        ]
    }
    participants_payload = {
        "participants": [
            {
                "id": p["id"],
                "name": p["name"],
                "bookshelf": p.get("bookshelf"),
                "requests": p.get("requests", []),
            }
            for p in participants
        ]
    }
    requests_payload = {
        "requests": [
            {
                "id": r["id"],
                "from_user": r["from_user"],
                "to_user": r["to_user"],
                "book_title": r["book_title"],
                "status": r["status"],
                "deadline": r.get("deadline"),
            }
            for r in requests
        ]
    }
    combined = {
        "books": books_payload["books"],
        "participants": participants_payload["participants"],
        "requests": requests_payload["requests"],
    }
    return json.dumps(combined, indent=4, sort_keys=True, ensure_ascii=False)
