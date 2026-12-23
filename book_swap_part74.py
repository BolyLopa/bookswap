# === Stage 74: Тесты импорта и экспорта ===
# Project: BookSwap
import csv
import io
import json
from bookswap.records import Book, Application
from bookswap.records import shelf, participant, application


def export_json(records) -> str:
    payload = {
        "shelves": [shelf.to_dict() for shelf in records.shelves],
        "participants": [participant.to_dict() for participant in records.participants],
        "applications": [application.to_dict() for application in records.applications],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def import_json(text: str) -> dict:
    payload = json.loads(text)
    records = RecordsBuilder()
    for shelf in payload["shelves"]:
        records.add_shelf(**shelf)
    for participant in payload["participants"]:
        records.add_participant(**participant)
    for application in payload["applications"]:
        records.add_application(**application)
    return records


def export_csv(records, fieldnames, has_header=True) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, restval="")
    writer.writeheader()
    for record in records.iter_records(fieldnames):
        writer.writerow(record)
    return buffer.getvalue()


def import_csv(text: str, fieldnames) -> list:
    buffer = io.StringIO(text)
    reader = csv.DictReader(buffer)
    return [
        dict(row)
        for row in reader
        if any(value.strip() for value in row.values())
    ]
