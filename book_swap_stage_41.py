# === Stage 41: Экспорт в CSV ===
# Project: BookSwap
import csv
import io


def export_books_to_csv(books):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    writer.writerow(["title", "author", "owner", "status"])
    for book in books:
        writer.writerow([book["title"], book["author"], book["owner"], book["status"]])
    return buffer.getvalue()


def export_applications_to_csv(applications):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    writer.writerow(["id", "book", "from_user", "to_user", "deadline"])
    for application in applications:
        writer.writerow([
            application["id"],
            application["book"],
            application["from_user"],
            application["to_user"],
            application["deadline"],
        ])
    return buffer.getvalue()


def export_participants_to_csv(participants):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    writer.writerow(["id", "name", "email", "joined_at"])
    for participant in participants:
        writer.writerow([
            participant["id"],
            participant["name"],
            participant["email"],
            participant["joined_at"],
        ])
    return buffer.getvalue()
