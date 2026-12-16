
from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):

    # Validate task details
    if not validate_task_title(title):
        return

    if not validate_task_description(description):
        return

    if not validate_due_date(due_date):
        return

    # Create task dictionary
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    # Add task to tasks list
    tasks.append(task)

    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):

    # Check whether the task index is valid
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return

    # Mark selected task as complete
    tasks[index]["completed"] = True

    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):

    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if len(pending_tasks) == 0:
        print("No pending tasks currently.")
        return

    print("\nPending Tasks:")

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"\nTask Number: {index + 1}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):

    if len(tasks) == 0:
        return 0

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    progress = (completed_tasks / len(tasks)) * 100

    return progress
