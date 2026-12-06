# === Stage 42: Импорт из CSV ===
# Project: BookSwap
import csv
import io
from typing import List, Dict


def _normalize_header(header: str) -> str:
    return header.strip().lower()


def _clean_field(value: str) -> str:
    return value.strip() if value is not None else ""


class Book:
    def __init__(self, title: str, author: str, owner: str, status: str):
        self.title = title
        self.author = author
        self.owner = owner
        self.status = status

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, owner={self.owner!r}, status={self.status!r})"


def parse_csv_string(csv_text: str, delimiter: str = ",") -> List[Book]:
    books: List[Book] = []
    reader = csv.reader(io.StringIO(csv_text), delimiter=delimiter)
    rows = list(reader)
    if not rows:
        return books

    header = rows[0]
    header_map: Dict[str, int] = {
        _normalize_header(h): i for i, h in enumerate(header)
    }

    for row in rows[1:]:
        if not row or all(_clean_field(cell) == "" for cell in row):
            continue

        def get(field: str) -> str:
            index = header_map.get(field)
            if index is None or index >= len(row):
                return ""
            return _clean_field(row[index])

        title = get("title")
        author = get("author")
        owner = get("owner")
        status = get("status")

        if not title:
            continue

        books.append(Book(title, author, owner, status))

    return books


def parse_csv_file(path: str, delimiter: str = ",") -> List[Book]:
    with open(path, "r", encoding="utf-8", newline="") as handle:
        return parse_csv_string(handle.read(), delimiter=delimiter)


if __name__ == "__main__":
    sample = (
        "title,author,owner,status\n"
        "The Hobbit,J.R.R. Tolkien,Ada,available\n"
        "Dune,Frank Herbert,Bob,read\n"
        "\n\n"
        "1984,George Orwell,Carol,available\n"
    )

    parsed = parse_csv_string(sample)
    for book in parsed:
        print(book)

    assert len(parsed) == 3, f"Expected 3 books, got {len(parsed)}"
    assert parsed[0].title == "The Hobbit"
    assert parsed[1].author == "Frank Herbert"
    assert parsed[2].owner == "Carol"
    assert parsed[2].status == "available"
    print("All assertions passed.")
