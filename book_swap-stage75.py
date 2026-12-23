# === Stage 75: Проверки на случайных данных ===
# Project: BookSwap
import random

def random_book(title_pool, author_pool, owner_pool):
    return {
        "title": random.choice(title_pool),
        "author": random.choice(author_pool),
        "owner": random.choice(owner_pool),
        "state": random.choice(["available", "reserved", "borrowed"]),
    }

def random_claim(book_pool, participants):
    book = random.choice(book_pool)
    return {
        "book_id": book["id"],
        "from": random.choice(participants),
        "to": random.choice(participants),
        "deadline": random.randint(1, 30),
    }

def random_participants(count):
    return [f"user_{i}" for i in range(count)]

def random_titles(count):
    return [f"Title {i}" for i in range(count)]

def random_authors(count):
    return [f"Author {i}" for i in range(count)]

def random_owners(participants):
    return list(participants)

def check_consistency(books, claims):
    claim_book_ids = {c["book_id"] for c in claims}
    book_ids = {b["id"] for b in books}
    return claim_book_ids.issubset(book_ids), len(books), len(claims)

def seed_run(seed_value, book_count, participant_count):
    random.seed(seed_value)
    titles = random_titles(book_count)
    authors = random_authors(book_count)
    participants = random_participants(participant_count)
    books = []
    for i in range(book_count):
        books.append(random_book(titles, authors, participants))
        books[i]["id"] = i
    claims = []
    for _ in range(book_count):
        claims.append(random_claim(books, participants))
    ok, b, c = check_consistency(books, claims)
    return ok, b, c

if __name__ == "__main__":
    result = seed_run(42, 20, 5)
    print(result)
