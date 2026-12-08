# === Stage 46: Отчёт в Markdown ===
# Project: BookSwap
import datetime


def render_markdown_report(shelves, participants, requests, due_dates):
    lines = []
    lines.append("# BookSwap Report")
    lines.append("")
    lines.append(f"Generated: {datetime.datetime.now().isoformat(sep='T')}")
    lines.append("")

    lines.append("## Shelves")
    lines.append("")
    lines.append("| Shelf ID | Title | Author | Owner |")
    lines.append("| --- | --- | --- | --- |")
    for shelf in shelves:
        lines.append(f"| {shelf['id']} | {shelf['title']} | {shelf['author']} | {shelf['owner']} |")
    lines.append("")

    lines.append("## Participants")
    lines.append("")
    lines.append("| Participant ID | Name |")
    lines.append("| --- | --- |")
    for participant in participants:
        lines.append(f"| {participant['id']} | {participant['name']} |")
    lines.append("")

    lines.append("## Requests")
    lines.append("")
    lines.append("| Request ID | Book | From | To | Status | Due |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for request in requests:
        status = request["status"]
        if status == "pending":
            due = due_dates.get(request["request_id"], "-")
            lines.append(
                f"| {request['request_id']} | {request['book']} | "
                f"{request['from']} | {request['to']} | {status} | {due} |"
            )
        else:
            lines.append(
                f"| {request['request_id']} | {request['book']} | "
                f"{request['from']} | {request['to']} | {status} | - |"
            )
    lines.append("")

    return "\n".join(lines)


def export_markdown(shelves, participants, requests, due_dates):
    return render_markdown_report(shelves, participants, requests, due_dates)
