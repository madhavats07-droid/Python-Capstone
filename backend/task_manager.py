
import csv
from pathlib import Path
from datetime import date

TASK_FILE = Path("data/tasks.csv")

FIELDS = ["id", "title", "category", "priority", "status", "date"]


def load_tasks():
    if not TASK_FILE.exists():
        return []

    with open(TASK_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_tasks(tasks):
    TASK_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(TASK_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tasks)


def add_task(title, category, priority):
    tasks = load_tasks()

    if tasks:
        new_id = max(int(task["id"]) for task in tasks) + 1
    else:
        new_id = 1

    task = {
        "id": str(new_id),
        "title": title,
        "category": category,
        "priority": priority,
        "status": "Pending",
        "date": date.today().strftime("%d-%m-%Y")
    }

    tasks.append(task)
    save_tasks(tasks)


def update_task_status(task_id, status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == str(task_id):
            task["status"] = status
            break

    save_tasks(tasks)


def delete_task(task_id):
    tasks = load_tasks()

    tasks = [
        task for task in tasks
        if task["id"] != str(task_id)
    ]

    save_tasks(tasks)


def get_task_summary():
    tasks = load_tasks()

    total = len(tasks)
    completed = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )
    pending = total - completed

    return total, completed, pending
