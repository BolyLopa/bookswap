# === Stage 48: Табличный вывод ===
# Project: BookSwap
def truncate(value, width):
    value = str(value)
    if len(value) <= width:
        return value
    return value[: width - 1] + "…"


def table(headers, rows, column_widths):
    rows = [list(headers)] + [truncate(cell, w) for row in rows for w, cell in zip(column_widths, row)]
    column_widths = [
        max(len(row[i]) for row in rows)
        for i in range(len(headers))
    ]

    separator = "  ".join("-" * w for w in column_widths)
    lines = [
        separator,
        "  ".join(truncate(h, w) for h, w in zip(headers, column_widths)),
        separator,
    ]

    for row in rows:
        lines.append("  ".join(truncate(cell, w) for cell, w in zip(row, column_widths)))

    return "\n".join(lines)


if __name__ == "__main__":
    print(table(
        ["Title", "Author", "Owner", "Status"],
        [
            ["War and Peace", "Tolstoy", "Alice", "Available"],
            ["A Very Long Book Title That Needs Truncation", "Some Author", "Bob", "Reserved"],
        ],
        [15, 15, 10, 12],
    ))
