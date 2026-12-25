# === Stage 79: Индексы по полям ===
# Project: BookSwap
from collections import defaultdict


class BookIndex:
    def __init__(self):
        self._by_title = defaultdict(list)
        self._by_author = defaultdict(list)

    def add(self, book):
        self._by_title[book.title].append(book)
        self._by_author[book.author].append(book)

    def by_title(self, needle):
        return self._by_title.get(needle, [])

    def by_author(self, needle):
        return self._by_author.get(needle, [])

    def clear(self):
        self._by_title.clear()
        self._by_author.clear()
