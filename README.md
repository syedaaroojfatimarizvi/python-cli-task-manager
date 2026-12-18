# Python CLI Task Manager

## 1. Project Title and Overview

**Project Studio: CLI Task Manager** is a command-line application, written in pure Python (no external libraries), that helps users organize and manage their daily tasks.

The project contains **two separate, independent Python programs**:

| File | Purpose |
|------|---------|
| `task_manager.py` | Interactive, menu-based task manager (add, display, search, update, delete, filter by category, count). |
| `task_summary_analyzer.py` | Collects task information and generates a task summary and progress report. |

### Repository Structure

```
python-cli-task-manager/
│
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```

---

## 2. Description of Both Programs

### Program 1: `task_manager.py` (CLI Task Manager)

A menu-based program that keeps running until the user chooses **Exit**. Tasks are stored in a Python list while the program is running (data is not saved to a file).

| Menu option | Feature | Details |
|-------------|---------|---------|
| 1 | Add a new task | Asks for title and description (empty or spaces-only values are rejected), lets the user choose a category (`Study`, `Work`, `Personal`, `Health`), gives the task a unique ID and sets the status to `Pending`. |
| 2 | Display all tasks | Shows ID, title, description, category and status of every task, or a message if there are no tasks. |
| 3 | Search for a task | Search by **task ID** (exact match) or by **title** (case-insensitive, partial match). Shows the matching task(s) or a not-found message. |
| 4 | Update task status | Validates the task ID and lets the user choose `Pending` or `Completed`. |
| 5 | Delete a task | Deletes a task by ID, shows a confirmation message, and handles invalid or unavailable IDs. |
| 6 | Display tasks by category | Shows only the tasks of the selected category. |
| 7 | Count tasks | Shows the total, pending and completed task counts. |
| 8 | Exit | Ends the program. |

Additional behaviour:

- Invalid menu choices show an error message and the menu is displayed again (the program does not crash).
- Categories and statuses can be selected by **number** (for example `2`) or by **name** (for example `work`, case-insensitive).
- Task IDs start at 1 and are **never reused**, even after a task is deleted.
- Pressing `Ctrl+C` / `Ctrl+D` ends the program with a friendly message instead of a traceback.

### Program 2: `task_summary_analyzer.py` (Task Summary and Progress Analyzer)

A separate program that works **independently** of Program 1. It collects its own task information and then prints a summary report.

1. Asks how many tasks the user wants to analyze (a whole number, `0` or more; invalid input is rejected).
2. For each task, collects the **title**, **category** and **status**.
3. Validates that the title is not empty, the category is one of `Study`, `Work`, `Personal`, `Health`, and the status is one of `Pending`, `Completed` (case-insensitive).
4. Stores the tasks in a list of dictionaries.
5. Prints a **summary report** containing:
   - total number of tasks
   - number of completed tasks
   - number of pending tasks
   - number of tasks in each category
   - task completion percentage (2 decimal places)
   - list of pending tasks
   - list of completed tasks
6. If the user enters `0` tasks, a message is shown and the program ends without errors (no division by zero).

---

## 3. Python Concepts Used

| Concept | How it is used in the programs |
|---------|--------------------------------|
| **Variables and data types** | `str` (title, description), `int` (task ID, counts), `float` (completion percentage), `list` (all tasks), `dict` (one task record), `tuple` (fixed options). |
| **Input and output** | `input()` reads the user's choices and task details; `print()` displays menus, tasks and reports. |
| **Conditional statements** | `if` / `elif` / `else` choose the action for each menu option and validate user input. |
| **Loops** | `while True` keeps the menu running and repeats prompts until valid input is entered; `for` loops display, search, filter and count tasks (and `for ... in range()` collects tasks in Program 2). |
| **Functions and parameters** | Each feature is its own function (for example `add_task()`, `search_task()`, `generate_summary(task_list)`); helper functions take parameters such as `prompt`, `options` and `task_id`. |
| **Return values** | Functions such as `find_task_by_id()`, `choose_option()`, `get_valid_title()` and `generate_summary()` return values to the caller. |
| **Local and global scope** | `tasks` and `next_task_id` are global variables in Program 1; `add_task()` uses the `global` keyword to change `next_task_id`. All other variables are local to their functions. |
| **String handling and methods** | `.strip()` removes extra spaces, `.title()` normalizes categories and statuses (`study` becomes `Study`), `.lower()` enables case-insensitive search, `.isdecimal()` checks for numeric IDs, `.join()` builds option lists. |
| **Lists and list operations** | `.append()` adds tasks, `.remove()` deletes a task, `len()` counts tasks. |
| **Tuples** | `CATEGORIES = ("Study", "Work", "Personal", "Health")` and `STATUSES = ("Pending", "Completed")` store fixed options; tuple unpacking gives `PENDING, COMPLETED = STATUSES`. |
| **Searching and filtering** | Tasks are searched by ID or title and filtered by category using loops and conditions. |
| **Input validation and error handling** | Empty inputs, invalid categories/statuses/IDs/menu choices are rejected with messages; `try` / `except` handles `EOFError` and `KeyboardInterrupt`. |
| **Formatted output (f-strings)** | All messages, task details and reports use f-strings, for example `f"Completion percentage: {percentage:.2f}%"`. |

---

## 4. How to Run Both Programs

**Requirements:** Python 3.6 or later (f-strings are used). No extra libraries are needed. The programs were tested with Python 3.12.3.

1. Clone the repository (or download the files) and open a terminal in the project folder:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager.git
cd python-cli-task-manager
```

2. Run **Program 1** (CLI Task Manager):

```bash
python task_manager.py
```

3. Run **Program 2** (Task Summary and Progress Analyzer):

```bash
python task_summary_analyzer.py
```

> On some systems (Linux / macOS) use `python3` instead of `python`.

The two programs are completely separate. Each one can be run on its own, and neither one needs the other.

---

## 5. Sample Input and Output

In the samples below, the text typed by the user appears after each prompt.

### Program 1: `task_manager.py`

Sample session: view tasks while the list is empty, add a task, mark it as completed, view all tasks, count tasks and exit.

```text
Welcome to the CLI Task Manager!

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 2

--- All Tasks ---
No tasks available. Add a task first.

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 1

--- Add a New Task ---
Enter task title: Finish assignment
Enter task description: Complete the Python project

Select category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter category number or name: 1

Task added successfully with ID 1.

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 4

--- Update Task Status ---
Enter the ID of the task to update: 1
Current status of task 1: Pending

Select status:
  1. Pending
  2. Completed
Enter status number or name: 2
Task 1 status updated to Completed.

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 2

--- All Tasks ---
Total tasks: 1
----------------------------------------
ID          : 1
Title       : Finish assignment
Description : Complete the Python project
Category    : Study
Status      : Completed
----------------------------------------

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 7

--- Task Count ---
Total tasks     : 1
Pending tasks   : 0
Completed tasks : 1

========================================
          CLI TASK MANAGER
========================================
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
========================================
Enter your choice (1-8): 8

Thank you for using the CLI Task Manager. Goodbye!
```

### Program 2: `task_summary_analyzer.py`

**Sample 1: five tasks (mixture of completed and pending)**

```text
Welcome to the Task Summary and Progress Analyzer!
How many tasks do you want to analyze? 5

--- Enter details for task 1 of 5 ---
Task 1 - Enter title: Math homework
Task 1 - Enter category (Study/Work/Personal/Health): Study
Task 1 - Enter status (Pending/Completed): Completed

--- Enter details for task 2 of 5 ---
Task 2 - Enter title: Team meeting
Task 2 - Enter category (Study/Work/Personal/Health): Work
Task 2 - Enter status (Pending/Completed): Pending

--- Enter details for task 3 of 5 ---
Task 3 - Enter title: Buy groceries
Task 3 - Enter category (Study/Work/Personal/Health): Personal
Task 3 - Enter status (Pending/Completed): Completed

--- Enter details for task 4 of 5 ---
Task 4 - Enter title: Morning jog
Task 4 - Enter category (Study/Work/Personal/Health): Health
Task 4 - Enter status (Pending/Completed): Completed

--- Enter details for task 5 of 5 ---
Task 5 - Enter title: Read notes
Task 5 - Enter category (Study/Work/Personal/Health): Study
Task 5 - Enter status (Pending/Completed): Pending

========================================
          TASK SUMMARY REPORT
========================================
Total tasks          : 5
Completed tasks      : 3
Pending tasks        : 2
Completion percentage: 60.00%

Tasks in each category:
  Study    : 2
  Work     : 1
  Personal : 1
  Health   : 1

Pending tasks:
  1. Team meeting (Work)
  2. Read notes (Study)

Completed tasks:
  1. Math homework (Study)
  2. Buy groceries (Personal)
  3. Morning jog (Health)
========================================
```

**Sample 2: zero tasks**

```text
Welcome to the Task Summary and Progress Analyzer!
How many tasks do you want to analyze? 0

No tasks to analyze. Please run the program again and enter at least 1 task.
```

---

## 6. Unit Cases & Test Cases with Test Results

**How the tests were run:** every test below was **actually executed**. Each program was run in its own empty folder, the test inputs were fed to the program through standard input, and the complete output was checked against the expected result. Tests were run with Python 3.12.3 on 16 December 2026.

**Overall result: 33 of 33 tests passed, 0 failed** (Program 1: 20 of 20 passed; Program 2: 13 of 13 passed).

### Program 1: `task_manager.py`

| ID | Test scenario | Type | Expected result | Actual result | Status |
|----|---------------|------|-----------------|---------------|--------|
| P1-01 | Add a valid task (category by number) and view it | Valid | Task is created with ID 1, category Work and status Pending, and appears in the task list. | Output matched: `Task added successfully with ID 1.`; `Title       : Finish report`; `Description : Write the final report` and program ended normally. | Pass |
| P1-02 | Empty / blank task title is rejected, then valid title accepted | Invalid | Error shown for an empty title and for a blank (spaces only) title; user is asked again; task saved only after a valid title. | Output matched: `Error: Task title cannot be empty.`; `Task added successfully with ID 1.`; `Title       : Buy milk` and program ended normally. | Pass |
| P1-03 | Empty / blank task description is rejected, then valid one accepted | Invalid | Error shown for an empty and a blank description; user is asked again; task saved after a valid description. | Output matched: `Error: Task description cannot be empty.`; `Task added successfully with ID 1.`; `Description : Leg day workout` and program ended normally. | Pass |
| P1-04 | Invalid category (name and number) rejected; lowercase name 'health' accepted | Invalid | Error shown for category `Sports`, `9` and `0`; user is asked again; lowercase `health` is accepted as Health. | Output matched: `Error: Invalid category.`; `Task added successfully with ID 1.`; `Category    : Health` and program ended normally. | Pass |
| P1-05 | View tasks when the list is empty | Boundary | Message saying that no tasks are available. | Output matched: `No tasks available. Add a task first.` and program ended normally. | Pass |
| P1-06 | Search existing task by ID | Valid | Task with ID 1 is found and its details are displayed. | Output matched: `Task found:`; `ID          : 1`; `Title       : Read book` and program ended normally. | Pass |
| P1-07 | Search existing task by title (case-insensitive, partial) | Valid | Search `BOOK` finds `Read book` (case-insensitive, partial match); the other task is not shown. | Output matched: `1 matching task(s) found:`; `Title       : Read book` and program ended normally. | Pass |
| P1-08 | Search non-existing task (by ID and by title) | Invalid | Not-found message for ID 99 and for title `xyz`. | Output matched: `Task not found: there is no task with ID 99.`; `Task not found: no task title contains 'xyz'.` and program ended normally. | Pass |
| P1-09 | Search with invalid ID text, invalid search option, and search on empty list | Invalid | Messages for searching an empty list, a non-numeric ID (`abc`) and an invalid search option (`7`); no crash. | Output matched: `No tasks available. Nothing to search.`; `Error: Task ID must be a whole number`; `Invalid search option. Please enter 1 or 2.` and program ended normally. | Pass |
| P1-10 | Update task status Pending -> Completed | Valid | Status changes from Pending to Completed; the change shows in the task list and in the counts. | Output matched: `Current status of task 1: Pending`; `Task 1 status updated to Completed.`; `Status      : Completed` and program ended normally. | Pass |
| P1-11 | Update status: invalid ID, non-numeric ID, invalid status, same status | Invalid | Errors for unknown ID 99, non-numeric ID and invalid status `Done`; selecting the same status gives a no-change message. | Output matched: `Error: Task with ID 99 not found.`; `Error: Task ID must be a whole number`; `Error: Invalid status.` and program ended normally. | Pass |
| P1-12 | Delete a task; delete same ID again (not found); non-numeric ID; delete last task; view empty list | Valid/Invalid | Deletion confirmation shown; deleting an already deleted ID gives a not-found error; non-numeric ID gives an error; list is empty after all tasks are deleted. | Output matched: `Task 1 ('A') has been deleted successfully.`; `Error: Task with ID 1 not found.`; `Error: Task ID must be a whole number` and program ended normally. | Pass |
| P1-13 | Delete on an empty list | Boundary | Message saying there are no tasks to delete. | Output matched: `No tasks available to delete.` and program ended normally. | Pass |
| P1-14 | Invalid menu options do not crash the program | Invalid | `Invalid choice` message for `abc`, `0`, `9`, blank input and `1.5`; menu is shown again; program does not crash. | Output matched: `Invalid choice. Please enter a number between 1 and 8.`; `Thank you for using the CLI Task Manager. Goodbye!` and program ended normally. | Pass |
| P1-15 | Exit the application | Valid | Goodbye message is printed and the program ends. | Output matched: `Thank you for using the CLI Task Manager. Goodbye!` and program ended normally. | Pass |
| P1-16 | Display tasks by category (only matching category shown) and empty category | Valid/Boundary | Selecting Study shows only the 2 Study tasks; selecting Health (no tasks) shows a no-tasks message. | Output matched: `Tasks in the Study category (2):`; `Title       : Study A`; `Title       : Study B` and program ended normally. | Pass |
| P1-17 | Count tasks: total, pending, completed | Valid/Boundary | Counts are 0 / 0 / 0 for an empty list; after adding 3 tasks and completing 1 they are total 3, pending 2, completed 1. | Output matched: `Total tasks     : 0`; `Pending tasks   : 0`; `Completed tasks : 0` and program ended normally. | Pass |
| P1-18 | Task IDs stay unique (an ID is not reused after deletion) | Boundary | IDs 1, 2 and 3 are assigned; ID 2 is not reused after that task is deleted. | Output matched: `Task added successfully with ID 1.`; `Task added successfully with ID 2.`; `Task added successfully with ID 3.` and program ended normally. | Pass |
| P1-19 | Boundary: very long title and special characters are stored unchanged | Boundary | A 100+ character title containing an apostrophe and a description with symbols are stored and displayed unchanged. | Output matched: `Title       : Don't panic! xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx…`; `Description : Desc with symbols @#$%` and program ended normally. | Pass |
| P1-20 | Input ends unexpectedly (Ctrl+D) - no crash | Invalid | If input ends unexpectedly (Ctrl+D), a goodbye message is shown and there is no traceback. | Output matched: `Program interrupted. Goodbye!` and program ended normally. | Pass |

### Program 2: `task_summary_analyzer.py`

| ID | Test scenario | Type | Expected result | Actual result | Status |
|----|---------------|------|-----------------|---------------|--------|
| P2-01 | Multiple valid tasks - mixture of completed and pending (3 of 5 completed = 60%) | Valid | Total 5, Completed 3, Pending 2, Completion 60.00%; Study 2, Work 1, Personal 1, Health 1. | Output matched: `Total tasks          : 5`; `Completed tasks      : 3`; `Pending tasks        : 2` and program ended normally. | Pass |
| P2-02 | Zero tasks | Boundary | Message `No tasks to analyze.`; no report and no division-by-zero error. | Output matched: `No tasks to analyze.` and program ended normally. | Pass |
| P2-03 | Empty / blank task title is rejected | Invalid | Error shown for an empty and a blank title; user is asked again; task accepted after a valid title. | Output matched: `Error: Task title cannot be empty.`; `Total tasks          : 1`; `1. Write essay (Study)` and program ended normally. | Pass |
| P2-04 | Invalid category and invalid status are rejected | Invalid | Errors for categories `Sports`, `123`, blank and statuses `Done`, `Finished`; user is asked again; valid values accepted; 100.00%. | Output matched: `Error: Invalid category.`; `Error: Invalid status.`; `Total tasks          : 1` and program ended normally. | Pass |
| P2-05 | All tasks completed (100% completion) | Valid/Boundary | Completed 3, Pending 0, Completion 100.00%. | Output matched: `Completed tasks      : 3`; `Pending tasks        : 0`; `Completion percentage: 100.00%` and program ended normally. | Pass |
| P2-06 | All tasks pending (0% completion) | Valid/Boundary | Completed 0, Pending 3, Completion 0.00%. | Output matched: `Completed tasks      : 0`; `Pending tasks        : 3`; `Completion percentage: 0.00%` and program ended normally. | Pass |
| P2-07 | Mixture: 1 completed, 2 pending (33.33%) | Valid | Completed 1, Pending 2, Completion 33.33%. | Output matched: `Completion percentage: 33.33%`; `Completed tasks      : 1`; `Pending tasks        : 2` and program ended normally. | Pass |
| P2-08 | Multiple tasks in the same category | Valid | Study 3, Work 0, Personal 0, Health 0. | Output matched: `Study    : 3`; `Work     : 0`; `Personal : 0` and program ended normally. | Pass |
| P2-09 | Invalid task count (text, negative, decimal, blank) then valid count | Invalid | Error shown for `abc`, `-2`, `2.5` and blank task count; user is asked again; `1` is accepted. | Output matched: `Error: Please enter a whole number (0 or more).`; `Total tasks          : 1` and program ended normally. | Pass |
| P2-10 | Boundary: exactly one task | Boundary | Total 1, Completion 0.00%, the single pending task is listed. | Output matched: `Total tasks          : 1`; `Completion percentage: 0.00%`; `1. Single (Personal)` and program ended normally. | Pass |
| P2-11 | Case-insensitive category/status input accepted (study / COMPLETED) | Valid | `study` and `COMPLETED` are accepted and shown as Study / Completed; 100.00%. | Output matched: `Study    : 1`; `Completed tasks      : 1`; `Completion percentage: 100.00%` and program ended normally. | Pass |
| P2-12 | Program 2 runs independently of Program 1 (task_manager.py not imported) | Valid | The program runs correctly when it is the only file in its folder (no `task_manager.py` present) and contains no import statements. | Output matched: `Total tasks          : 1` and program ended normally. | Pass |
| P2-13 | Input ends unexpectedly (Ctrl+D) - no crash | Invalid | If input ends unexpectedly (Ctrl+D), a goodbye message is shown and there is no traceback. | Output matched: `Program interrupted. Goodbye!` and program ended normally. | Pass |

---

## 7. Author Details

| Detail | Information |
|--------|-------------|
| **GitHub Username** | syedaaroojfatimarizvi |
| **GitHub Repository URL** | https://github.com/syedaaroojfatimarizvi/python-cli-task-manager |
| **Email Address** | aroojrizvidev@gmail.com |
