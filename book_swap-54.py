# === Stage 54: Буфер журнала ===
# Project: BookSwap
from collections import deque


class Log:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._messages = deque()

    def add(self, message):
        self._messages.append(message)
        while len(self._messages) > self._capacity:
            self._messages.popleft()

    def tail(self, count):
        if count <= 0:
            return []
        if count > len(self._messages):
            count = len(self._messages)
        return list(self._messages)[-count:]

    def clear(self):
        self._messages.clear()

    def __len__(self):
        return len(self._messages)
