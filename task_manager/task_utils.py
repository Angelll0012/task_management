from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Create an empty list to store tasks
tasks = []


# Function to add a new task
def add_task(title, description, due_date):

    # Check whether all the task details are valid
    if not validate_task_title(title):
        print("Error: Task title cannot be empty.")
        return

    if not validate_task_description(description):
        print("Error: Task description cannot be empty.")
        return

    if not validate_due_date(due_date):
        print("Error: Please enter a valid date (YYYY-MM-DD).")
        return

    # Create a dictionary containing the task details
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    # Add the dictionary to the tasks list
    tasks.append(task)

    print("Task added successfully!")


# Function to mark a task as complete
def mark_task_as_complete(index, tasks=tasks):

    # Check whether the task number exists
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return

    # Change the task completion status to True
    tasks[index]["completed"] = True

    print("Task marked as complete!")


# Function to display pending tasks
def view_pending_tasks(tasks=tasks):

    # Check whether there are any tasks
    if len(tasks) == 0:
        print("No tasks available.")
        return

    # Keep track of whether a pending task was found
    pending_found = False

    # Go through each task in the list
    for index, task in enumerate(tasks):

        # Display only tasks that are not completed
        if task["completed"] == False:
            print(f"\nTask Number: {index + 1}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")

            pending_found = True

    # Display a message if all tasks are complete
    if pending_found == False:
        print("No pending tasks.")


# Function to calculate task progress
def calculate_progress(tasks=tasks):

    # Check whether the task list is empty
    if len(tasks) == 0:
        progress = 0
    else:
        # Count the tasks that have been completed
        completed_tasks = 0

        for task in tasks:
            if task["completed"] == True:
                completed_tasks += 1

        # Calculate the percentage of completed tasks
        progress = (completed_tasks / len(tasks)) * 100

    return progress
