# === Stage 30: Цепочки обмена ===
# Project: BookSwap
def find_exchange_cycles(participants):
    # participants: dict mapping book_id -> owner_id
    # returns list of cycles where each book can be swapped so every owner
    # receives a book they wanted, based on the demand graph.

    demand = {}
    for book_id, owner_id in participants.items():
        demand.setdefault(owner_id, set()).add(book_id)

    cycles = []

    def find_cycle_from(start):
        visited = [start]
        current = start
        while True:
            if current not in demand:
                return None
            if current in visited:
                return visited[visited.index(current):]
            current = next(iter(demand.get(current, set())))

    for owner_id in participants:
        if owner_id in visited_ids:
            continue
        visited_ids.add(owner_id)
        cycle = find_cycle_from(owner_id)
        if cycle:
            cycles.append(cycle)

    return cycles


if __name__ == "__main__":
    people = {
        "alice": {"book": "book1", "wants": "book2"},
        "bob": {"book": "book2", "wants": "book3"},
        "carol": {"book": "book3", "wants": "book1"},
    }

    owner_to_book = {name: data["book"] for name, data in people.items()}
    want_to_book = {name: data["wants"] for name, data in people.items()}

    demand = {want_to_book[name]: name for name in people}

    cycles = find_exchange_cycles(demand)
    print("Exchange cycles found:")
    for cycle in cycles:
        print(" -> ".join(cycle + [cycle[0]]))
