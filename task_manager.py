# task_manager.py

tasks = []  # Global task list (max 8)

def get_task_by_id(task_id):
    """Return task dictionary by ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None
