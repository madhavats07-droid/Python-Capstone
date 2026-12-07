import matplotlib.pyplot as plt
from collections import Counter
from backend.task_manager import load_tasks


def create_task_chart():
    tasks = load_tasks()

    if not tasks:
        print("No tasks available for creating charts.")
        return

    completed = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    pending = sum(
        1 for task in tasks
        if task["status"] == "Pending"
    )

    categories = Counter(
        task["category"] for task in tasks
    )

    plt.figure(figsize=(10, 4))

    # Task Status Chart
    plt.subplot(1, 2, 1)

    plt.bar(
        ["Completed", "Pending"],
        [completed, pending]
    )

    plt.title("Task Status")
    plt.ylabel("Number of Tasks")

    # Category Chart
    plt.subplot(1, 2, 2)

    plt.bar(
        categories.keys(),
        categories.values()
    )

    plt.title("Category-wise Tasks")
    plt.ylabel("Number of Tasks")

    plt.tight_layout()

    plt.savefig("visualization/task_report.png")

    plt.show()
