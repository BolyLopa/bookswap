# === Stage 63: Отмена и повтор ===
# Project: BookSwap
def undo_last_action(operations_stack):
    """Return the most recent operation and remove it from the stack."""
    if not operations_stack:
        return None
    return operations_stack.pop()


def redo_last_action(operations_stack, operations_redo_stack):
    """Move the top redo operation to the main stack and return it."""
    if not operations_redo_stack:
        return None
    return operations_redo_stack.pop()


class Operation:
    def __init__(self, action, book_id):
        self.action = action
        self.book_id = book_id


class BookSwap:
    def __init__(self):
        self.shelves = {}
        self.participants = {}
        self.requests = {}
        self.schedules = {}
        self.operations_stack = []
        self.operations_redo_stack = []

    def record_action(self, action, book_id):
        self.operations_stack.append(
            Operation(action, book_id)
        )
        self.operations_redo_stack.clear()

    def undo(self):
        operation = undo_last_action(self.operations_stack)
        if not operation:
            return False
        self._revert(operation)
        return True

    def redo(self):
        operation = redo_last_action(
            self.operations_stack, self.operations_redo_stack
        )
        if not operation:
            return False
        self._apply(operation)
        return True

    def _apply(self, operation):
        book_id = operation.book_id
        if operation.action == "add":
            self.shelves[book_id] = {"owner": None, "status": "available"}
        elif operation.action == "swap":
            old_owner = self.shelves.get(book_id, {}).get("owner")
            if old_owner in self.participants:
                self.participants[old_owner]["books"].remove(book_id)
        elif operation.action == "remove":
            self.shelves.pop(book_id, None)

    def _revert(self, operation):
        book_id = operation.book_id
        if operation.action == "add":
            self.shelves.pop(book_id, None)
        elif operation.action == "swap":
            self.shelves[book_id]["owner"] = None
        elif operation.action == "remove":
            self.shelves[book_id] = {"owner": None, "status": "available"}

    def swap_books(self, book_id, participant_id):
        if book_id not in self.shelves:
            return False
        if participant_id not in self.participants:
            return False
        self.shelves[book_id]["owner"] = participant_id
        self.participants[participant_id]["books"].append(book_id)
        self.record_action("swap", book_id)
        return True
