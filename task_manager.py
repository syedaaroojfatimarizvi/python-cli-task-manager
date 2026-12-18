"""
Project Studio: CLI Task Manager (Program 1)

A menu-based command-line application to add, view, search, update,
delete, filter and count daily tasks.

Run with:  python3 task_manager.py
"""

import sys

# Tuples: fixed options that never change while the program runs
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global variables shared by the functions below
tasks = []        # list of task dictionaries
next_task_id = 1  # counter that guarantees every task ID is unique


# ----------------------------------------------------------------------
# Input helpers
# ----------------------------------------------------------------------
def read_input(prompt):
    """Read one line from the user and strip surrounding spaces.

    If the input stream ends (Ctrl+D / Ctrl+C) the program exits politely
    instead of crashing with a traceback.
    """
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting Task Manager. Goodbye!")
        sys.exit(0)


def parse_whole_number(text):
    """Return text as an int if it is a whole number (0, 1, 2, ...), else None."""
    if text.isascii() and text.isdigit():
        return int(text)
    return None


def get_required_input(prompt, field_name):
    """Keep asking until the user types a non-empty value."""
    while True:
        value = read_input(prompt)
        if value:
            return value
        print(f"{field_name} cannot be empty. Please try again.")


def choose_option(label, options):
    """Show numbered options and return the one chosen by number or name."""
    print(f"Select a {label}:")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")

    while True:
        choice = read_input(f"Enter {label} number or name: ")
        number = parse_whole_number(choice)
        if number is not None and 1 <= number <= len(options):
            return options[number - 1]
        if choice.title() in options:
            return choice.title()
        print(f"Invalid {label}. Please choose one of: {', '.join(options)}.")


# ----------------------------------------------------------------------
# Task helpers
# ----------------------------------------------------------------------
def find_task_by_id(task_id):
    """Return the task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def show_task(task):
    """Print the details of a single task."""
    print("-" * 40)
    print(f"ID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


def show_tasks(task_list):
    """Print every task in task_list followed by a closing line."""
    for task in task_list:
        show_task(task)
    print("-" * 40)


def ask_for_task(action):
    """Ask for a task ID and return the matching task (or None with a message)."""
    raw_id = read_input(f"Enter the ID of the task to {action}: ")
    task_id = parse_whole_number(raw_id)
    if task_id is None:
        print("Invalid ID. Please enter a positive whole number.")
        return None

    task = find_task_by_id(task_id)
    if task is None:
        print(f"Task not found. No task with ID {task_id} exists.")
    return task


# ----------------------------------------------------------------------
# Menu operations
# ----------------------------------------------------------------------
def add_task():
    """Create a new task with a unique ID and the status 'Pending'."""
    global next_task_id

    print("\n--- Add a New Task ---")
    title = get_required_input("Enter task title: ", "Task title")
    description = get_required_input("Enter task description: ", "Task description")
    category = choose_option("category", CATEGORIES)

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    next_task_id += 1
    print(f"Task added successfully with ID {task['id']} (Status: Pending).")


def display_all_tasks():
    """Show every stored task."""
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available.")
        return
    show_tasks(tasks)


def search_task():
    """Search for a task by ID or by (part of) its title."""
    print("\n--- Search for a Task ---")
    print("Search by:")
    print("  1. Task ID")
    print("  2. Task title")
    option = read_input("Enter your choice (1-2): ")

    if option == "1":
        task = ask_for_task("search for")
        if task is not None:
            print("Task found:")
            show_tasks([task])
    elif option == "2":
        keyword = read_input("Enter the task title (or part of it): ")
        if not keyword:
            print("Search text cannot be empty.")
            return
        matches = []
        for task in tasks:
            if keyword.lower() in task["title"].lower():
                matches.append(task)
        if matches:
            print(f"{len(matches)} matching task(s) found:")
            show_tasks(matches)
        else:
            print(f"Task not found. No task title matches '{keyword}'.")
    else:
        print("Invalid search option. Please enter 1 or 2.")


def update_task_status():
    """Change the status of an existing task."""
    print("\n--- Update Task Status ---")
    task = ask_for_task("update")
    if task is None:
        return

    print(f"Current status of '{task['title']}': {task['status']}")
    new_status = choose_option("status", STATUSES)
    task["status"] = new_status
    print(f"Task {task['id']} status updated to {new_status}.")


def delete_task():
    """Delete a task using its ID."""
    print("\n--- Delete a Task ---")
    task = ask_for_task("delete")
    if task is None:
        return

    tasks.remove(task)
    print(f"Task {task['id']} ('{task['title']}') deleted successfully.")


def display_tasks_by_category():
    """Show only the tasks that belong to the chosen category."""
    print("\n--- Display Tasks by Category ---")
    category = choose_option("category", CATEGORIES)

    filtered = []
    for task in tasks:
        if task["category"] == category:
            filtered.append(task)

    if len(filtered) == 0:
        print(f"No tasks found in the {category} category.")
    else:
        print(f"Tasks in the {category} category:")
        show_tasks(filtered)


def count_tasks():
    """Display the total, pending and completed task counts."""
    print("\n--- Task Count ---")
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        elif task["status"] == "Completed":
            completed += 1

    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


# ----------------------------------------------------------------------
# Main menu
# ----------------------------------------------------------------------
def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 40)
    print("        PROJECT STUDIO: TASK MANAGER")
    print("=" * 40)
    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")


def main():
    """Show the menu again and again until the user chooses Exit."""
    print("Welcome to the CLI Task Manager!")
    while True:
        show_menu()
        choice = read_input("Enter your choice (1-8): ")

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
            print("Thank you for using the Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
