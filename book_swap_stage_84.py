# === Stage 84: События приложения ===
# Project: BookSwap
from collections import defaultdict


class BookEvent:
    def __init__(self, book_id, event_type):
        self.book_id = book_id
        self.event_type = event_type


class EventBus:
    def __init__(self):
        self._subscribers = defaultdict(list)

    def subscribe(self, book_id, handler):
        self._subscribers[book_id].append(handler)

    def unsubscribe(self, book_id, handler):
        handlers = self._subscribers.get(book_id, [])
        if handler in handlers:
            handlers.remove(handler)
            if not handlers:
                del self._subscribers[book_id]

    def publish(self, book_id, event_type):
        for handler in list(self._subscribers.get(book_id, [])):
            handler(book_id, event_type)


class BookNotifier:
    def __init__(self):
        self._bus = EventBus()

    def subscribe(self, book_id, handler):
        self._bus.subscribe(book_id, handler)

    def notify(self, book_id, event_type):
        self._bus.publish(book_id, event_type)

    def clear(self):
        self._bus._subscribers.clear()


def register_book_events(notifier, handlers):
    for book_id, handler in handlers.items():
        notifier.subscribe(book_id, handler)


def make_change_handler(book_id):
    def _handler(event_type, payload):
        print(f"[{book_id}] {event_type}: {payload}")
    return _handler


def dispatch_book_event(notifier, book_id, event_type, payload=None):
    notifier.notify(book_id, event_type)
