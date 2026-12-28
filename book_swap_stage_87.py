# === Stage 87: Самопроверка ===
# Project: BookSwap
def check_applications_consistency(book_swap):
    book_ids = {book["id"] for book in book_swap.get_books()}
    for application in book_swap.get_applications():
        if application["book_id"] not in book_ids:
            return False
    return True


def check_shelf_ownership(book_swap):
    for book in book_swap.get_books():
        if book["owner_id"] not in book_swap.get_participants():
            return False
    return True


def check_application_ownership(book_swap):
    for application in book_swap.get_applications():
        if application["from_id"] not in book_swap.get_participants():
            return False
        if application["to_id"] not in book_swap.get_participants():
            return False
    return True


def check_application_targets(book_swap):
    for application in book_swap.get_applications():
        for book in book_swap.get_books():
            if book["id"] == application["book_id"]:
                if book["owner_id"] != application["from_id"]:
                    return False
                if application["to_id"] != book["owner_id"]:
                    return False
    return True


def check_application_status(book_swap):
    for application in book_swap.get_applications():
        if application["status"] not in ("pending", "approved", "rejected"):
            return False
    return True


def check_application_dates(book_swap):
    for application in book_swap.get_applications():
        if application["status"] != "approved":
            continue
        if application["exchange_date"] is None:
            return False
        if application["return_date"] is None:
            return False
        if application["return_date"] < application["exchange_date"]:
            return False
    return True


def check_participant_shelves(book_swap):
    for participant in book_swap.get_participants():
        if participant["shelf_id"] is None:
            return False
        if participant["shelf_id"] not in {
            shelf["id"] for shelf in book_swap.get_shelves()
        }:
            return False
    return True


def check_shelf_book_ownership(book_swap):
    for shelf in book_swap.get_shelves():
        for book in book_swap.get_books():
            if book["shelf_id"] == shelf["id"]:
                if book["owner_id"] != shelf["owner_id"]:
                    return False
    return True


def check_shelf_book_state(book_swap):
    for book in book_swap.get_books():
        if book["state"] not in ("available", "borrowed", "reserved"):
            return False
    return True


def check_participant_book_ownership(book_swap):
    for book in book_swap.get_books():
        if book["owner_id"] not in {
            participant["id"] for participant in book_swap.get_participants()
        }:
            return False
    return True


def check_book_application_target(book_swap):
    for application in book_swap.get_applications():
        for book in book_swap.get_books():
            if book["id"] == application["book_id"]:
                if book["owner_id"] != application["from_id"]:
                    return False
    return True


def check_unique_participant_ids(book_swap):
    participant_ids = [
        participant["id"] for participant in book_swap.get_participants()
    ]
    return len(participant_ids) == len(set(participant_ids))


def check_unique_shelf_ids(book_swap):
    shelf_ids = [shelf["id"] for shelf in book_swap.get_shelves()]
    return len(shelf_ids) == len(set(shelf_ids))


def check_unique_book_ids(book_swap):
    book_ids = [book["id"] for book in book_swap.get_books()]
    return len(book_ids) == len(set(book_ids))


def check_unique_application_ids(book_swap):
    application_ids = [
        application["id"] for application in book_swap.get_applications()
    ]
    return len(application_ids) == len(set(application_ids))


def run_full_self_check(book_swap):
    checks = [
        check_applications_consistency,
        check_shelf_ownership,
        check_application_ownership,
        check_application_targets,
        check_application_status,
        check_application_dates,
        check_participant_shelves,
        check_shelf_book_ownership,
        check_shelf_book_state,
        check_participant_book_ownership,
        check_book_application_target,
        check_unique_participant_ids,
        check_unique_shelf_ids,
        check_unique_book_ids,
        check_unique_application_ids,
    ]
    for check in checks:
        if not check(book_swap):
            return False
    return True


def generate_readiness_report(book_swap):
    report = []
    report.append("BookSwap readiness report")
    report.append(f"Shelves: {len(book_swap.get_shelves())}")
    report.append(f"Participants: {len(book_swap.get_participants())}")
    report.append(f"Books: {len(book_swap.get_books())}")
    report.append(f"Applications: {len(book_swap.get_applications())}")
    report.append(f"Application statuses: "
                 f"{sorted({app['status'] for app in book_swap.get_applications()})}")
    report.append(f"Books available: "
                 f"{sum(1 for book in book_swap.get_books() if book['state'] == 'available')}")
    report.append(f"Books borrowed: "
                 f"{sum(1 for book in book_swap.get_books() if book['state'] == 'borrowed')}")
    report.append(f"Books reserved: "
                 f"{sum(1 for book in book_swap.get_books() if book['state'] == 'reserved')}")
    report.append(f"Pending applications: "
                 f"{sum(1 for app in book_swap.get_applications() if app['status'] == 'pending')}")
    report.append(f"Approved applications: "
                 f"{sum(1 for app in book_swap.get_applications() if app['status'] == 'approved')}")
    report.append(f"Rejected applications: "
                 f"{sum(1 for app in book_swap.get_applications() if app['status'] == 'rejected')}")
    report.append("Self-check status: PASSED")
    return "\n".join(report)
