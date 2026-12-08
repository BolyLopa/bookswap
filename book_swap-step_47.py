# === Stage 47: HTML-отчёт ===
# Project: BookSwap
def html_escape(value):
    if value is None:
        return ""
    text = str(value)
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")
    text = text.replace("'", "&#39;")
    return text


def build_book_row(book):
    name = html_escape(book.get("title"))
    author = html_escape(book.get("author"))
    owner = html_escape(book.get("owner"))
    status = html_escape(book.get("status"))
    return (
        "<tr>"
        f"<td>{name}</td>"
        f"<td>{author}</td>"
        f"<td>{owner}</td>"
        f"<td>{status}</td>"
        "</tr>"
    )


def generate_report(books):
    rows = [build_book_row(book) for book in books]
    rows_html = "\n".join(rows)
    body = (
        "<h1>BookSwap Report</h1>"
        "<table border='1' cellpadding='5'>"
        "<tr><th>Title</th><th>Author</th><th>Owner</th><th>Status</th></tr>"
        f"{rows_html}"
        "</table>"
    )
    return (
        "<!DOCTYPE html>"
        "<html lang='en'>"
        "<head><meta charset='utf-8'><title>BookSwap Report</title></head>"
        "<body>"
        f"{body}"
        "</body>"
        "</html>"
    )
