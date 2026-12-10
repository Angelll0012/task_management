# Import functions and the tasks list
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)


# Define the main function
def main():

    # Keep displaying the menu until the user exits
    while True:

        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        # Ask the user to select an option
        choice = input("Enter your choice (1-5): ")

        # Option 1: Add a new task
        if choice == "1":

            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            add_task(title, description, due_date)

        # Option 2: Mark a task as complete
        elif choice == "2":

            # Check whether there are tasks available
            if len(tasks) == 0:
                print("No tasks available to complete.")

            else:
                # Display available tasks
                for index, task in enumerate(tasks):
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{index + 1}. {task['title']} - {status}")

                try:
                    # Ask the user which task to complete
                    task_number = int(input("Enter task number: "))

                    # Convert the task number to a list index
                    mark_task_as_complete(task_number - 1)

                except ValueError:
                    print("Please enter a valid number.")

        # Option 3: View pending tasks
        elif choice == "3":

            view_pending_tasks()

        # Option 4: View progress
        elif choice == "4":

            progress = calculate_progress()

            print(f"Task completion progress: {progress:.2f}%")

        # Option 5: Exit the program
        elif choice == "5":

            print("Exiting the program...")
            break

        # Handle incorrect menu choices
        else:
            print("Invalid choice. Please try again.")


# Run the main function
if __name__ == "__main__":
    main()
