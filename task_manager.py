from storage import save_tasks

# Add a new task to the task list
def add_task(tasks):

    # Get task title from user
    title = input("Enter Task : ")

    # Prevent empty task title
    if not title:
        print("Task cannot be empty.")
        return

    # Get task priority from user
    priority = input("Enter Priority (High/Medium/Low) : ").strip().capitalize()

    # Validate priority
    if not priority in ["High", "Medium", "Low"]:
        print("Invalid priority. Please enter High, Medium, or Low.")
        return

    # Get task due date from user
    due_date = input("Enter Due Date (YYYY-MM-DD) : ").strip()

    # Validate due date
    if not due_date:
        print("Due date cannot be empty.")
        return

    # Create a task dictionary
    task = {
        "title" : title,
        "completed" : False,
        "priority" : priority,
        "due_date" : due_date
    }

    # Add task to the list
    tasks.append(task)

    # Save updated task list
    save_tasks(tasks)

    print("Task Added Successfully!")

# Display all tasks
def view_tasks(tasks):

    if len(tasks) == 0:
        print("No Task Found.")
        return
    
    # Show status icon based on completion state
    for index, task in enumerate(tasks, start=1):
        status = "🟢" if task["completed"] else "🔴"
        print(f"{index}. {task['title']} | Priority: {task['priority']} | Due Date: {task['due_date']} | Status: {status}")

# Mark a task as completed
def complete_task(tasks):

    if len(tasks) == 0:
        print("No Task Found.")
        return

    view_tasks(tasks)

    try:
        number = int(input("Enter Task Number : "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # Check if task number is valid
    if 1 <= number <= len(tasks):

        if tasks[number - 1]["completed"]:
            print("Task is already completed.")
            return
        
        tasks[number - 1]["completed"] = True

        save_tasks(tasks)

        print("Task Completed!")

    else:
            print("Invalid Task Number.")

# Delete a task from the list
def delete_task(tasks):

    if len(tasks) == 0:
        print("No Task Found.")
        return
    
    view_tasks(tasks)

    try:
        number = int(input("Enter task number: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= number <= len(tasks):

        # Remove selected task and store it in a variable to show the title after deletion
        deleted = tasks.pop(number - 1)

        save_tasks(tasks)

        print(f"{deleted['title']} deleted.")

    else:
            print("Invalid Task Number.")

# Update the title of an existing task
def edit_task(tasks):

    if len(tasks) == 0:
        print("No Task Found.")
        return

    view_tasks(tasks)

    try:
        number = int(input("Enter Task Number : "))
    except ValueError:
        print("Enter Valid Number.")
        return
    
    if 1 <= number <= len(tasks):

        # Get new title and new priority from user
        new_title = input("Enter New Task Title : ").strip()
        new_priority = input("Enter New Priority (High/Medium/Low) : ").strip().capitalize()

        if not new_title:
            print("Task title cannot be empty.")
            return
        
        # Update task title and priority
        tasks[number - 1]["title"] = new_title
        tasks[number - 1]["priority"] = new_priority

        save_tasks(tasks)
        print("Task Updated Successfully!")
    else:
         print("Invalid Task Number.")

# Search tasks by keyword in the title
def search_task(tasks):

    if len(tasks) == 0:
        print("No Task Found.")
        return
    
    # Get search keyword from user
    keyword = input("Enter keyword to search : ").strip().lower()

    # Find matching tasks
    found_tasks = [task for task in tasks if keyword in task["title"].lower()]

    if found_tasks:
        print("Search Results: ")
        for index, task in enumerate(found_tasks, start=1):
            status = "🟢" if task["completed"] else "🔴"
            print(f"{index}. {task['title']} | Priority: {task['priority']} | Due Date: {task['due_date']} | Status: {status}")
    else:
        print("No matching task found.")
