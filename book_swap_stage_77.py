# === Stage 77: Замеры производительности ===
# Project: BookSwap
import time

from datetime import datetime


def run_benchmarks(books, requests):
    """Замерить время основных операций на наборе из 1000 записей."""
    sample = books[:1000]
    sample_requests = requests[:1000]

    def measure(label, func):
        start = time.perf_counter()
        result = func()
        elapsed = time.perf_counter() - start
        print(f"{label}: {elapsed:.6f} s")
        return result

    measure("find book", lambda: [books.index(b) for b in sample])

    def add_book():
        for _ in range(len(sample)):
            books.append({"title": "Bench Book", "author": "A", "owner": "me", "status": "available"})

    measure("add book", add_book)

    def add_request():
        for b in sample:
            requests.append({"book": b, "from": "me", "to": "you", "deadline": datetime.now()})

    measure("add request", add_request)

    def find_requests_by_book():
        for b in sample:
            [r for r in sample_requests if r["book"] is b]

    measure("filter requests", find_requests_by_book)

    def sort_requests():
        sorted(sample_requests, key=lambda r: r["deadline"])

    measure("sort requests", sort_requests)

    return elapsed


if __name__ == "__main__":
    run_benchmarks(books, requests)
