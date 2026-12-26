# === Stage 80: Генератор демо-данных ===
# Project: BookSwap
"""BookSwap demo data generator: builds large, reproducible datasets from a seed."""

import random
import string


FIRST_NAMES = [
    "Alice", "Bob", "Carol", "David", "Eve", "Frank", "Grace", "Heidi",
    "Ivan", "Judy", "Kevin", "Laura", "Mike", "Nina", "Omar", "Paula",
    "Quinn", "Rita", "Sam", "Tara", "Uma", "Victor", "Wendy", "Xena",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
    "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
]

BOOK_TITLES = [
    "The Hobbit", "1984", "To Kill a Mockingbird", "Pride and Prejudice",
    "The Great Gatsby", "Moby-Dick", "War and Peace", "Don Quixote",
    "The Catcher in the Rye", "Brave New World", "Animal Farm", "The Lord of the Rings",
    "Harry Potter and the Philosopher's Stone", "The Da Vinci Code",
    "Sapiens", "A Brief History of Time", "The Selfish Gene", "Gödel, Escher, Bach",
    "Dune", "The Name of the Wind", "Ender's Game", "Neuromancer",
    "The Pragmatic Programmer", "Clean Code", "Design Patterns",
]

GENRES = [
    "Fiction", "Science Fiction", "Fantasy", "Mystery", "Non-fiction",
    "History", "Philosophy", "Technology", "Poetry", "Biography",
]

CONDITIONS = [
    "new", "good", "very_good", "fair", "poor",
]


def _unique_id(prefix):
    return f"{prefix}-{random.randint(100000, 999999)}"


def generate_participants(count):
    """Return a list of participant dicts with unique ids and profiles."""
    participants = []
    for _ in range(count):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        email = f"{first.lower()}.{last.lower()}{random.randint(1, 99)}@example.com"
        participant = {
            "id": _unique_id("P"),
            "first_name": first,
            "last_name": last,
            "email": email,
        }
        participants.append(participant)
    return participants


def generate_books(count, participants):
    """Return a list of book dicts owned by random participants."""
    books = []
    for _ in range(count):
        title = random.choice(BOOK_TITLES)
        genre = random.choice(GENRES)
        author = " ".join(random.choice(LAST_NAMES) for _ in range(2))
        owner = random.choice(participants)
        condition = random.choice(CONDITIONS)
        book = {
            "id": _unique_id("B"),
            "title": title,
            "author": author,
            "owner_id": owner["id"],
            "genre": genre,
            "condition": condition,
            "isbn": "".join(random.choices(string.digits, k=13)),
        }
        books.append(book)
    return books


def generate_requests(count, participants, books):
    """Return request dicts pairing a requester with a target book owner."""
    requests = []
    for _ in range(count):
        requester = random.choice(participants)
        target = random.choice(participants)
        book = random.choice(books)
        days = random.randint(1, 30)
        request = {
            "id": _unique_id("R"),
            "requester_id": requester["id"],
            "target_owner_id": target["id"],
            "book_id": book["id"],
            "created_at": _iso_date(days),
            "deadline_days": days,
            "status": random.choice(["pending", "accepted", "rejected", "completed"]),
        }
        requests.append(request)
    return requests


def _iso_date(offset_days):
    """Return an ISO-like date string shifted by the given number of days."""
    today = random.randint(2023, 2024)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{today:04d}-{month:02d}-{day:02d}"


def generate_dataset(seed, num_participants=500, num_books=2000, num_requests=5000):
    """Generate a full BookSwap dataset deterministically from a seed."""
    rng = random.Random(seed)

    participants = generate_participants(num_participants)
    books = generate_books(num_books, participants)
    requests = generate_requests(num_requests, participants, books)

    rng.shuffle(participants)
    rng.shuffle(books)
    rng.shuffle(requests)

    return {
        "seed": seed,
        "participants": participants,
        "books": books,
        "requests": requests,
    }
