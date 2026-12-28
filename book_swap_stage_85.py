# === Stage 85: Вспомогательные функции ===
# Project: BookSwap
from datetime import date, timedelta


def create_book(title, author, owner, status="available", published=None):
    book = {
        "id": None,
        "title": title,
        "author": author,
        "owner": owner,
        "status": status,
        "published": published,
    }
    return book


def assign_book_id(book, book_id):
    book["id"] = book_id
    return book


def mark_book_reserved(book):
    book["status"] = "reserved"
    return book


def mark_book_exchanged(book):
    book["status"] = "exchanged"
    return book


def mark_book_available(book):
    book["status"] = "available"
    return book


def get_book_owner(book):
    return book["owner"]


def set_book_owner(book, owner):
    book["owner"] = owner
    return book


def create_request(requester, giver, book_title, deadline=None):
    request = {
        "id": None,
        "requester": requester,
        "giver": giver,
        "book_title": book_title,
        "deadline": deadline,
        "status": "pending",
    }
    return request


def assign_request_id(request, request_id):
    request["id"] = request_id
    return request


def set_request_status(request, status):
    request["status"] = status
    return request


def get_request_deadline(request):
    return request["deadline"]


def build_deadline(days_from_today):
    return date.today() + timedelta(days=days_from_today)


def is_request_expired(request):
    return request["deadline"] < date.today()


def find_book_by_title(books, title):
    for book in books:
        if book["title"] == title:
            return book
    return None


def find_book_by_owner(books, owner):
    return [book for book in books if book["owner"] == owner]


def find_request_by_id(requests, request_id):
    for request in requests:
        if request["id"] == request_id:
            return request
    return None


def find_request_by_giver(requests, giver):
    return [request for request in requests if request["giver"] == giver]


def find_request_by_requester(requests, requester):
    return [request for request in requests if request["requester"] == requester]


def count_available_books(books):
    return sum(1 for book in books if book["status"] == "available")


def count_pending_requests(requests):
    return sum(1 for request in requests if request["status"] == "pending")
