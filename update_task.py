# update_task.py
from task_manager import get_task_by_id

def update_task():
    """Update task description by ID."""
    try:
        task_id = int(input("Enter Task ID to update: "))
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return

    task = get_task_by_id(task_id)
    if not task:
        print("❌ Task not found!")
        return

    new_desc = input("Enter new task description: ").strip()
    if not new_desc:
        print("❌ Description cannot be empty.")
        return

    task["task"] = new_desc
    print(f"✅ Task {task_id} updated successfully!")
