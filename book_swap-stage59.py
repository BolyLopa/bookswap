# === Stage 59: Подкоманды изменения ===
# Project: BookSwap
import argparse
import datetime


def add_edit_parser(subparsers):
    parser = subparsers.add_parser("edit", help="Edit shelf or participant fields")
    parser.add_argument("entity", choices=["shelf", "participant"])
    parser.add_argument("id", type=int)
    parser.add_argument("--title", help="Set new book title")
    parser.add_argument("--author", help="Set new book author")
    parser.add_argument("--owner", help="Set new book owner id")
    parser.add_argument("--status", help="Set new book status")
    parser.set_defaults(func=edit_entity)


def add_delete_parser(subparsers):
    parser = subparsers.add_parser("delete", help="Delete a shelf or participant")
    parser.add_argument("entity", choices=["shelf", "participant"])
    parser.add_argument("id", type=int)
    parser.set_defaults(func=delete_entity)


def add_report_parser(subparsers):
    parser = subparsers.add_parser("report", help="Report book requests by date range")
    parser.add_argument("start", type=datetime.date.fromisoformat)
    parser.add_argument("end", type=datetime.date.fromisoformat)
    parser.set_defaults(func=report_requests)


def edit_entity(args, data):
    if args.entity == "shelf":
        shelf = data["shelves"].get(args.id)
    else:
        shelf = None
        participant = data["participants"].get(args.id)
        if participant:
            shelf = participant["shelves"]
    if not shelf:
        print(f"No {args.entity} with id {args.id}")
        return
    if args.title:
        shelf["title"] = args.title
    if args.author:
        shelf["author"] = args.author
    if args.owner:
        shelf["owner"] = args.owner
    if args.status:
        shelf["status"] = args.status
    print(f"Shelf {args.id} updated")


def delete_entity(args, data):
    if args.entity == "shelf":
        shelf = data["shelves"].pop(args.id, None)
    else:
        shelf = None
        participant = data["participants"].pop(args.id, None)
        if participant:
            for shelf in participant["shelves"]:
                data["shelves"].pop(shelf["id"], None)
    if not shelf:
        print(f"No {args.entity} with id {args.id}")
        return
    print(f"{args.entity} {args.id} deleted")


def report_requests(args, data):
    requests = [
        r for r in data["requests"]
        if args.start <= r["created_at"] <= args.end
    ]
    print(f"{len(requests)} requests between {args.start} and {args.end}")
    for request in requests:
        print(f"  #{request['id']} {request['book_id']} -> {request['from_id']} -> {request['to_id']}")
