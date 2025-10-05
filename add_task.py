# add_task.py
from task_manager import tasks

def add_task():
    """Add a new task to the list."""
    if len(tasks) >= 8:
        print("❌ You cannot add more than 8 tasks.")
        return

    description = input("Enter task description: ").strip()
    if not description:
        print("❌ Task description cannot be empty.")
        return

    task_id = len(tasks) + 1
    tasks.append({"id": task_id, "task": description, "status": "Pending"})
    print(f"✅ Task '{description}' added successfully!")
