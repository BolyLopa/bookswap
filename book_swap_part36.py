# === Stage 36: Активность по дням недели ===
# Project: BookSwap
import collections


class ActivityDay:
    def __init__(self, day, count):
        self.day = day
        self.count = count

    def __repr__(self):
        return f"ActivityDay({self.day}, {self.count})"


WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def build_activity_map(activities):
    weekly = collections.defaultdict(int)
    for activity in activities:
        if activity.day in WEEKDAYS:
            weekly[activity.day] += activity.count
    return weekly


def format_activity_map(weekly):
    lines = ["Activity map by weekday:"]
    for day in WEEKDAYS:
        lines.append(f"  {day:<10} {weekly.get(day, 0)}")
    return "\n".join(lines)


def print_activity_map(activities):
    weekly = build_activity_map(activities)
    print(format_activity_map(weekly))
