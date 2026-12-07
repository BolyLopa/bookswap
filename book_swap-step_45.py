# === Stage 45: Миграции схемы ===
# Project: BookSwap
"""
bookswap_migrations.py

Schema migrations for BookSwap, applied as a chain of small, independent
migration functions. Each migration receives the current data and returns
the updated data, so the whole chain is pure and easy to test.
"""

from copy import deepcopy


def new_schema(initial_shelves):
    """Return the initial dataset: empty participants and a list of shelves."""
    return {
        "shelves": deepcopy(initial_shelves),
        "participants": [],
    }


def add_participants(dataset):
    """Add participant records with unique identifiers."""
    participants = []
    for name in dataset.get("participants", []):
        participants.append({
            "id": f"p-{len(participants) + 1:03d}",
            "name": name,
            "shelves": [],
        })
    dataset["participants"] = participants
    return dataset


def seed_shelves(dataset):
    """Attach every participant to a default shelf."""
    for participant in dataset["participants"]:
        participant["shelves"] = [
            {"id": "s-001", "name": "general", "books": []}
        ]
    return dataset


def add_book_state(dataset):
    """Ensure every book has an explicit state field."""
    for shelf in dataset["shelves"]:
        for book in shelf.get("books", []):
            book.setdefault("state", "available")
    return dataset


def link_applications(dataset):
    """Attach each application to its target participant id."""
    for shelf in dataset["shelves"]:
        for book in shelf.get("books", []):
            for application in book.get("applications", []):
                application.setdefault("participant_id", None)
                application.setdefault("deadline", None)
    return dataset


def normalize_deadlines(dataset):
    """Convert deadline strings to ISO dates where possible."""
    for shelf in dataset["shelves"]:
        for book in shelf.get("books", []):
            for application in book.get("applications", []):
                deadline = application.get("deadline")
                if isinstance(deadline, str):
                    try:
                        from datetime import datetime
                        application["deadline"] = datetime.fromisoformat(deadline).date()
                    except ValueError:
                        application["deadline"] = None
    return dataset


def final_schema(dataset):
    """Mark the schema as migrated and return the finished dataset."""
    dataset["schema_version"] = 1
    return dataset


def migrate_schema(initial_shelves):
    """Apply the full migration chain to the initial dataset."""
    dataset = new_schema(initial_shelves)
    dataset = add_participants(dataset)
    dataset = seed_shelves(dataset)
    dataset = add_book_state(dataset)
    dataset = link_applications(dataset)
    dataset = normalize_deadlines(dataset)
    dataset = final_schema(dataset)
    return dataset


if __name__ == "__main__":
    raw = {
        "shelves": [
            {"id": "s-001", "name": "general", "books": [
                {"title": "Dune", "author": "Herbert", "owner": "Ada"},
            ]},
        ],
        "participants": ["Ada", "Bob"],
    }
    result = migrate_schema(raw)
    print(result)
