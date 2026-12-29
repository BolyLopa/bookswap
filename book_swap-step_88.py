# === Stage 88: Версия и список изменений ===
# Project: BookSwap
VERSION = "1.0.0"

CHANGES = [
    {"version": "1.0.0", "date": "2024-01-15", "notes": "Initial release: books, users, requests"},
    {"version": "1.0.1", "date": "2024-02-01", "notes": "Added shelve support for book storage"},
    {"version": "1.0.2", "date": "2024-02-20", "notes": "Added request lifecycle and deadlines"},
    {"version": "1.0.3", "date": "2024-03-10", "notes": "Added status tracking for books and requests"},
    {"version": "1.0.4", "date": "2024-03-25", "notes": "Added expiration handling for deadlines"},
    {"version": "1.0.5", "date": "2024-04-05", "notes": "Added VERSION constant and CHANGELOG structure"},
]


def print_project_info():
    print(f"BookSwap version: {VERSION}")
    print("Project changelog:")
    for change in CHANGES:
        print(f"  {change['version']} ({change['date']}): {change['notes']}")


if __name__ == "__main__":
    print_project_info()
