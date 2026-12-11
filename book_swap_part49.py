# === Stage 49: Карточка записи ===
# Project: BookSwap
def render_book_card(book):
    lines = []
    lines.append(f"Book: {book['title']}")
    lines.append(f"  Author: {book['author']}")
    lines.append(f"  Owner: {book['owner']}")
    lines.append(f"  Status: {book['status']}")
    if book['requests']:
        lines.append("  Requests:")
        for req in book['requests']:
            lines.append(f"    - {req['requester']} -> {req['status']}")
    else:
        lines.append("  Requests: none")
    return "\n".join(lines)
