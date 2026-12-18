"""
task_manager.py
Program 1: CLI Task Manager

A menu-based command-line application that lets a user add, view, search,
update, delete, filter and count daily tasks. Tasks are kept in memory (in a
list) while the program is running.
"""

# ---------------------------------------------------------------------------
# Constants (tuples are used because these options are fixed and never change)
# ---------------------------------------------------------------------------
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
PENDING, COMPLETED = STATUSES  # tuple unpacking: "Pending" and "Completed"

# ---------------------------------------------------------------------------
# Global variables (shared by all functions)
# ---------------------------------------------------------------------------
tasks = []        # list that stores every task (each task is a dictionary)
next_task_id = 1  # counter used to give every new task a unique ID


# ---------------------------------------------------------------------------
# Input helper functions
# ---------------------------------------------------------------------------
def get_non_empty_input(prompt, field_name):
    """Keep asking until the user types something other than blank text.

    Returns the stripped text entered by the user.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(f"Error: {field_name} cannot be empty. Please try again.")


def choose_option(label, options):
    """Show a numbered list of options and keep asking until a valid one is chosen.

    The user may type the option number (1, 2, ...) or the option name
    (case-insensitive). Returns the chosen option from the options tuple.
    """
    while True:
        print(f"\nSelect {label}:")
        for number, option in enumerate(options, start=1):
            print(f"  {number}. {option}")
        choice = input(f"Enter {label} number or name: ").strip()

        if choice.title() in options:
            return choice.title()
        if choice.isdecimal() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print(f"Error: Invalid {label}. Please choose from: {', '.join(options)}.")


def read_task_id(prompt):
    """Read a task ID from the user.

    Returns the ID as an integer, or None (after printing an error message)
    if the input is not a whole number.
    """
    raw_value = input(prompt).strip()
    if not raw_value.isdecimal():
        print("Error: Task ID must be a whole number (for example: 1).")
        return None
    return int(raw_value)


# ---------------------------------------------------------------------------
# Helper functions for working with tasks
# ---------------------------------------------------------------------------
def find_task_by_id(task_id):
    """Return the task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    """Print the details of a single task."""
    print("-" * 40)
    print(f"ID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


# ---------------------------------------------------------------------------
# Main features (one function per menu option)
# ---------------------------------------------------------------------------
def add_task():
    """Feature 1: add a new task."""
    global next_task_id  # we change the global counter, so we declare it global

    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Enter task title: ", "Task title")
    description = get_non_empty_input("Enter task description: ", "Task description")
    category = choose_option("category", CATEGORIES)

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": PENDING,  # every new task starts as Pending
    }
    tasks.append(task)
    next_task_id += 1
    print(f"\nTask added successfully with ID {task['id']}.")


def display_all_tasks():
    """Feature 2: display every task."""
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available. Add a task first.")
        return

    print(f"Total tasks: {len(tasks)}")
    for task in tasks:
        print_task(task)
    print("-" * 40)


def search_task():
    """Feature 3: search for a task by ID or by title."""
    print("\n--- Search for a Task ---")
    if len(tasks) == 0:
        print("No tasks available. Nothing to search.")
        return

    print("Search by:")
    print("  1. Task ID")
    print("  2. Task title")
    search_choice = input("Enter your choice (1 or 2): ").strip()

    if search_choice == "1":
        task_id = read_task_id("Enter task ID: ")
        if task_id is None:
            return
        task = find_task_by_id(task_id)
        if task is None:
            print(f"Task not found: there is no task with ID {task_id}.")
        else:
            print("Task found:")
            print_task(task)
            print("-" * 40)
    elif search_choice == "2":
        keyword = get_non_empty_input("Enter task title (or part of it): ", "Search text")
        matches = []
        for task in tasks:
            if keyword.lower() in task["title"].lower():
                matches.append(task)

        if len(matches) == 0:
            print(f"Task not found: no task title contains '{keyword}'.")
        else:
            print(f"{len(matches)} matching task(s) found:")
            for task in matches:
                print_task(task)
            print("-" * 40)
    else:
        print("Invalid search option. Please enter 1 or 2.")


def update_task_status():
    """Feature 4: change a task's status to Pending or Completed."""
    print("\n--- Update Task Status ---")
    if len(tasks) == 0:
        print("No tasks available to update.")
        return

    task_id = read_task_id("Enter the ID of the task to update: ")
    if task_id is None:
        return

    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current status of task {task_id}: {task['status']}")
    new_status = choose_option("status", STATUSES)

    if new_status == task["status"]:
        print(f"Task {task_id} is already {new_status}. No change made.")
    else:
        task["status"] = new_status
        print(f"Task {task_id} status updated to {new_status}.")


def delete_task():
    """Feature 5: delete a task using its ID."""
    print("\n--- Delete a Task ---")
    if len(tasks) == 0:
        print("No tasks available to delete.")
        return

    task_id = read_task_id("Enter the ID of the task to delete: ")
    if task_id is None:
        return

    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    title = task["title"]
    tasks.remove(task)
    print(f"Task {task_id} ('{title}') has been deleted successfully.")


def display_tasks_by_category():
    """Feature 6: display only the tasks that belong to one category."""
    print("\n--- Display Tasks by Category ---")
    category = choose_option("category", CATEGORIES)

    category_tasks = []
    for task in tasks:
        if task["category"] == category:
            category_tasks.append(task)

    if len(category_tasks) == 0:
        print(f"No tasks found in the {category} category.")
        return

    print(f"\nTasks in the {category} category ({len(category_tasks)}):")
    for task in category_tasks:
        print_task(task)
    print("-" * 40)


def count_tasks():
    """Feature 7: show total, pending and completed task counts."""
    print("\n--- Task Count ---")
    pending_count = 0
    completed_count = 0

    for task in tasks:
        if task["status"] == PENDING:
            pending_count += 1
        elif task["status"] == COMPLETED:
            completed_count += 1

    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {pending_count}")
    print(f"Completed tasks : {completed_count}")


# ---------------------------------------------------------------------------
# Menu and application flow
# ---------------------------------------------------------------------------
def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 40)
    print("          CLI TASK MANAGER")
    print("=" * 40)
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")
    print("=" * 40)


def main():
    """Run the menu loop until the user chooses Exit."""
    print("Welcome to the CLI Task Manager!")

    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("\nThank you for using the CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        # Handles Ctrl+C / Ctrl+D / end of input without showing a traceback
        print("\n\nProgram interrupted. Goodbye!")
