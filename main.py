# main.py
from add_task import add_task
from view_tasks import view_tasks
from update_task import update_task
from mark_done import mark_done
from delete_task import delete_task

def menu():
    while True:
        print("""
===== To-Do List Application =====
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task as Done
5. Delete Task
6. Exit
""")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("👋 Exiting program. Have a productive day!")
            break
        else:
            print("❌ Invalid choice. Please enter between 1 and 6.")

if __name__ == "__main__":
    menu()
