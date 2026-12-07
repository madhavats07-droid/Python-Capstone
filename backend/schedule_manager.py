
import json
from pathlib import Path

SCHEDULE_FILE = Path("data/schedules.json")


def load_schedule():
    if not SCHEDULE_FILE.exists():
        return []

    with open(SCHEDULE_FILE, "r") as file:
        return json.load(file)


def save_schedule(schedule):
    SCHEDULE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(SCHEDULE_FILE, "w") as file:
        json.dump(schedule, file, indent=4)


def add_schedule(title, time, duration):
    schedule = load_schedule()

    item = {
        "title": title,
        "time": time,
        "duration": duration
    }

    schedule.append(item)

    schedule.sort(key=lambda x: x["time"])

    save_schedule(schedule)


def delete_schedule(index):
    schedule = load_schedule()

    if 0 <= index < len(schedule):
        schedule.pop(index)

    save_schedule(schedule)
