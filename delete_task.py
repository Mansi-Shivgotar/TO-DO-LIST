# delete_task.py
from task_manager import tasks, get_task_by_id

def delete_task():
    """Delete a task by ID."""
    try:
        task_id = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return

    task = get_task_by_id(task_id)
    if not task:
        print("❌ Task not found!")
        return

    tasks.remove(task)
    print(f"🗑️ Task {task_id} deleted successfully!")

    # Reassign IDs
    for i, t in enumerate(tasks, start=1):
        t["id"] = i
