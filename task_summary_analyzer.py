"""
task_summary_analyzer.py
Program 2: Task Summary and Progress Analyzer

A standalone program that asks the user for a number of tasks, collects the
title, category and status of each task, and then prints a summary report.
This program does NOT depend on Program 1 (task_manager.py).
"""

# ---------------------------------------------------------------------------
# Constants (tuples are used because these options are fixed and never change)
# ---------------------------------------------------------------------------
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
PENDING, COMPLETED = STATUSES  # tuple unpacking: "Pending" and "Completed"


# ---------------------------------------------------------------------------
# Input functions
# ---------------------------------------------------------------------------
def get_task_count():
    """Ask how many tasks to analyze. Accepts 0 or any positive whole number."""
    while True:
        raw_value = input("How many tasks do you want to analyze? ").strip()
        if not raw_value.isdecimal():
            print("Error: Please enter a whole number (0 or more).")
            continue
        return int(raw_value)


def get_valid_title(task_number):
    """Ask for a task title and keep asking until it is not empty."""
    while True:
        title = input(f"Task {task_number} - Enter title: ").strip()
        if title:
            return title
        print("Error: Task title cannot be empty. Please try again.")


def get_valid_choice(prompt, options, field_name):
    """Ask until the user enters one of the allowed options (case-insensitive).

    Returns the matching option exactly as written in the options tuple.
    """
    while True:
        value = input(prompt).strip().title()
        if value in options:
            return value
        print(f"Error: Invalid {field_name}. Please enter one of: {', '.join(options)}.")


def collect_task(task_number):
    """Collect the details of one task and return them as a dictionary."""
    title = get_valid_title(task_number)
    category = get_valid_choice(
        f"Task {task_number} - Enter category ({'/'.join(CATEGORIES)}): ",
        CATEGORIES,
        "category",
    )
    status = get_valid_choice(
        f"Task {task_number} - Enter status ({'/'.join(STATUSES)}): ",
        STATUSES,
        "status",
    )
    return {"title": title, "category": category, "status": status}


# ---------------------------------------------------------------------------
# Calculation and report functions
# ---------------------------------------------------------------------------
def generate_summary(task_list):
    """Analyze the tasks and return the results in a dictionary."""
    total = len(task_list)
    completed_tasks = []
    pending_tasks = []

    # Start every category at 0 so that categories with no tasks are still shown
    category_counts = {}
    for category in CATEGORIES:
        category_counts[category] = 0

    for task in task_list:
        category_counts[task["category"]] += 1
        if task["status"] == COMPLETED:
            completed_tasks.append(task)
        else:
            pending_tasks.append(task)

    # Avoid division by zero when there are no tasks
    if total > 0:
        completion_percentage = (len(completed_tasks) / total) * 100
    else:
        completion_percentage = 0.0

    return {
        "total": total,
        "completed": len(completed_tasks),
        "pending": len(pending_tasks),
        "category_counts": category_counts,
        "percentage": completion_percentage,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
    }


def print_task_list(task_list):
    """Print a numbered list of tasks, or 'None' if the list is empty."""
    if len(task_list) == 0:
        print("  None")
        return
    for number, task in enumerate(task_list, start=1):
        print(f"  {number}. {task['title']} ({task['category']})")


def print_report(summary):
    """Print the summary report."""
    print("\n" + "=" * 40)
    print("          TASK SUMMARY REPORT")
    print("=" * 40)
    print(f"Total tasks          : {summary['total']}")
    print(f"Completed tasks      : {summary['completed']}")
    print(f"Pending tasks        : {summary['pending']}")
    print(f"Completion percentage: {summary['percentage']:.2f}%")

    print("\nTasks in each category:")
    for category in CATEGORIES:
        print(f"  {category:<9}: {summary['category_counts'][category]}")

    print("\nPending tasks:")
    print_task_list(summary["pending_tasks"])

    print("\nCompleted tasks:")
    print_task_list(summary["completed_tasks"])
    print("=" * 40)


# ---------------------------------------------------------------------------
# Program flow
# ---------------------------------------------------------------------------
def main():
    """Collect the tasks from the user and display the summary report."""
    print("Welcome to the Task Summary and Progress Analyzer!")
    count = get_task_count()

    if count == 0:
        print("\nNo tasks to analyze. Please run the program again and enter at least 1 task.")
        return

    task_list = []
    for task_number in range(1, count + 1):
        print(f"\n--- Enter details for task {task_number} of {count} ---")
        task_list.append(collect_task(task_number))

    summary = generate_summary(task_list)
    print_report(summary)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        # Handles Ctrl+C / Ctrl+D / end of input without showing a traceback
        print("\n\nProgram interrupted. Goodbye!")
