# view_tasks.py
from task_manager import tasks

def view_tasks():
    """Display all tasks."""
    if not tasks:
        print("No tasks available.")
        return

    print("\n===== Your To-Do List =====")
    for t in tasks:
        print(f"{t['id']}. {t['task']} - [{t['status']}]")
    print("===========================\n")
