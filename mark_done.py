# mark_done.py
from task_manager import get_task_by_id

def mark_done():
    """Mark a task as Done by ID."""
    try:
        task_id = int(input("Enter Task ID to mark as done: "))
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return

    task = get_task_by_id(task_id)
    if not task:
        print("❌ Task not found!")
        return

    if task["status"] == "Done":
        print("✅ Task is already marked as done.")
        return

    task["status"] = "Done"
    print(f"✅ Task {task_id} marked as Done!")
