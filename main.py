from storage import load_tasks, save_tasks
from task_manager import add_task, view_tasks, complete_task, delete_task, edit_task, search_task

tasks = load_tasks()

while True:
    print("\n========== To-Do List App ============")
    print("1. Add Task")
    print("2. View Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Edit Task")
    print("6. Search Task")
    print("7. Exit")

    choice = input("Choose option :")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        complete_task(tasks)

    elif choice == "4":
        delete_task(tasks)

    elif choice == "5":
        edit_task(tasks)

    elif choice == "6":
        search_task(tasks)

    elif choice == "7":
        print("Good Bye!")
        break

    else:
        print("Invalid choice.")