"""
Project Studio: Task Summary and Progress Analyzer (Program 2)

Collects task information from the user and prints a summary report.
This program is completely independent of task_manager.py.

Run with:  python3 task_summary_analyzer.py
"""

import sys

# Tuples: fixed options that never change while the program runs
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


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
        print("\nInput ended. Exiting Task Analyzer. Goodbye!")
        sys.exit(0)


def parse_whole_number(text):
    """Return text as an int if it is a whole number (0, 1, 2, ...), else None."""
    if text.isascii() and text.isdigit():
        return int(text)
    return None


def get_task_count():
    """Ask how many tasks to analyze; accept only 0 or a positive whole number."""
    while True:
        raw_count = read_input("How many tasks do you want to analyze? ")
        if not raw_count:
            print("Input cannot be empty. Please enter a whole number.")
            continue
        count = parse_whole_number(raw_count)
        if count is None:
            print("Invalid input. Please enter a whole number (0 or more).")
        else:
            return count


def get_title(position):
    """Ask for a task title until a non-empty one is entered."""
    while True:
        title = read_input(f"Task {position} - Enter task title: ")
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_category(position):
    """Ask for a category until one of the defined categories is entered."""
    while True:
        category = read_input(
            f"Task {position} - Enter category ({'/'.join(CATEGORIES)}): "
        ).title()
        if category in CATEGORIES:
            return category
        print(f"Invalid category. Please enter one of: {', '.join(CATEGORIES)}.")


def get_status(position):
    """Ask for a status until one of the defined statuses is entered."""
    while True:
        status = read_input(
            f"Task {position} - Enter status ({'/'.join(STATUSES)}): "
        ).title()
        if status in STATUSES:
            return status
        print(f"Invalid status. Please enter one of: {', '.join(STATUSES)}.")


def collect_tasks(count):
    """Collect `count` tasks from the user and return them as a list of dictionaries."""
    task_list = []
    for position in range(1, count + 1):
        print(f"\n--- Task {position} of {count} ---")
        title = get_title(position)
        category = get_category(position)
        status = get_status(position)
        task_list.append({"title": title, "category": category, "status": status})
    return task_list


# ----------------------------------------------------------------------
# Calculations
# ----------------------------------------------------------------------
def filter_by_status(task_list, status):
    """Return only the tasks that have the given status."""
    filtered = []
    for task in task_list:
        if task["status"] == status:
            filtered.append(task)
    return filtered


def count_by_category(task_list):
    """Return a dictionary with the number of tasks in every category."""
    counts = {}
    for category in CATEGORIES:
        counts[category] = 0
    for task in task_list:
        counts[task["category"]] += 1
    return counts


def calculate_completion_percentage(completed, total):
    """Return the completion percentage; 0.0 when there are no tasks."""
    if total == 0:
        return 0.0
    return completed / total * 100


# ----------------------------------------------------------------------
# Report
# ----------------------------------------------------------------------
def print_task_list(heading, task_list):
    """Print a numbered list of tasks under a heading."""
    print(f"\n{heading} ({len(task_list)}):")
    if len(task_list) == 0:
        print("  None")
        return
    for number, task in enumerate(task_list, start=1):
        print(f"  {number}. {task['title']} [{task['category']}]")


def generate_report(task_list):
    """Print the full summary report."""
    total = len(task_list)
    completed_tasks = filter_by_status(task_list, "Completed")
    pending_tasks = filter_by_status(task_list, "Pending")
    category_counts = count_by_category(task_list)
    percentage = calculate_completion_percentage(len(completed_tasks), total)

    print("\n" + "=" * 40)
    print("          TASK SUMMARY REPORT")
    print("=" * 40)
    print(f"Total tasks           : {total}")
    print(f"Completed tasks       : {len(completed_tasks)}")
    print(f"Pending tasks         : {len(pending_tasks)}")
    print(f"Completion percentage : {percentage:.1f}%")

    print("\nTasks in each category:")
    for category in CATEGORIES:
        print(f"  {category:<9}: {category_counts[category]}")

    print_task_list("Pending tasks", pending_tasks)
    print_task_list("Completed tasks", completed_tasks)
    print("=" * 40)


def main():
    """Collect the tasks, then show the report."""
    print("Welcome to the Task Summary and Progress Analyzer!")
    count = get_task_count()

    if count == 0:
        print("No tasks entered. There is nothing to analyze.")
        return

    task_list = collect_tasks(count)
    generate_report(task_list)


if __name__ == "__main__":
    main()
