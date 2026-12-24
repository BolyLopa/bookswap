# === Stage 76: Проверка целостности ===
# Project: BookSwap
def normalize_book(book):
    if not isinstance(book, dict):
        return None
    if 'title' not in book or 'author' not in book or 'owner' not in book or 'status' not in book:
        return None
    book['title'] = str(book['title']).strip()
    book['author'] = str(book['author']).strip()
    book['owner'] = str(book['owner']).strip()
    valid_statuses = ('available', 'reserved', 'swapped')
    if book['status'] not in valid_statuses:
        book['status'] = 'available'
    return book


def validate_books(books):
    fixed = []
    for book in books:
        fixed.append(normalize_book(book))
    return fixed


def validate_participants(participants):
    fixed = []
    for participant in participants:
        if not isinstance(participant, dict):
            fixed.append(None)
            continue
        if 'name' not in participant or 'user_id' not in participant:
            fixed.append(None)
            continue
        participant['name'] = str(participant['name']).strip()
        participant['user_id'] = str(participant['user_id']).strip()
        fixed.append(participant)
    return fixed


def validate_request(request):
    if not isinstance(request, dict):
        return None
    if 'book_id' not in request or 'participant_id' not in request or 'due_date' not in request:
        return None
    request['book_id'] = str(request['book_id']).strip()
    request['participant_id'] = str(request['participant_id']).strip()
    request['due_date'] = str(request['due_date']).strip()
    return request


def validate_requests(requests):
    fixed = []
    for request in requests:
        fixed.append(validate_request(request))
    return fixed


def check_integrity(books, participants, requests):
    fixed_books = validate_books(books)
    fixed_participants = validate_participants(participants)
    fixed_requests = validate_requests(requests)
    return fixed_books, fixed_participants, fixed_requests


def find_orphan_requests(requests, book_ids, participant_ids):
    valid = []
    for request in requests:
        if request is None:
            continue
        if request['book_id'] in book_ids and request['participant_id'] in participant_ids:
            valid.append(request)
    return valid


def find_orphan_books(books, participant_ids):
    valid = []
    for book in books:
        if book is None:
            continue
        if book['owner'] in participant_ids:
            valid.append(book)
    return valid


def find_orphan_participants(participants, book_ids, request_ids):
    valid = []
    for participant in participants:
        if participant is None:
            continue
        used = False
        for book in book_ids:
            if book['owner'] == participant['user_id']:
                used = True
                break
        for request in request_ids:
            if request['participant_id'] == participant['user_id']:
                used = True
                break
        if used:
            valid.append(participant)
    return valid


if __name__ == '__main__':
    raw_books = [
        {'title': '  War and Peace  ', 'author': 'Tolstoy', 'owner': 'alice', 'status': 'available'},
        {'title': 'Dune', 'author': 'Herbert', 'owner': 'bob', 'status': 'unknown'},
        {'title': '1984', 'author': 'Orwell', 'owner': 'carol', 'status': 'reserved'},
    ]
    raw_participants = [
        {'name': 'Alice', 'user_id': 'alice'},
        {'name': 'Bob', 'user_id': 'bob'},
        {'name': 'Carol', 'user_id': 'carol'},
        {'name': 'Dave', 'user_id': 'dave'},
    ]
    raw_requests = [
        {'book_id': '1', 'participant_id': 'bob', 'due_date': '2024-12-31'},
        {'book_id': '3', 'participant_id': 'dave', 'due_date': '2025-01-15'},
        {'book_id': '99', 'participant_id': 'bob', 'due_date': '2025-02-01'},
    ]

    books, participants, requests = check_integrity(raw_books, raw_participants, raw_requests)

    book_ids = [book['title'] for book in books]
    participant_ids = [participant['user_id'] for participant in participants]

    for book in books:
        print(f"Book: {book['title']} by {book['author']}, owner: {book['owner']}, status: {book['status']}")
    for participant in participants:
        print(f"Participant: {participant['name']}, id: {participant['user_id']}")
    for request in requests:
        print(f"Request: book {request['book_id']} to {request['participant_id']}, due: {request['due_date']}")

    orphans = find_orphan_requests(requests, book_ids, participant_ids)
    if orphans:
        print("Orphan requests:")
        for request in orphans:
            print(f"  book {request['book_id']} to {request['participant_id']}")

    orphan_books = find_orphan_books(books, participant_ids)
    if orphan_books:
        print("Orphan books:")
        for book in orphan_books:
            print(f"  {book['title']} owned by {book['owner']}")

    orphan_participants = find_orphan_participants(participants, book_ids, requests)
    if orphan_participants:
        print("Orphan participants:")
        for participant in orphan_participants:
            print(f"  {participant['name']} with id {participant['user_id']}")
