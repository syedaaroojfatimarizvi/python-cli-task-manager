![Project Studio: CLI Task Manager banner](banner.svg)

<p align="center">
  <a href="https://htmlpreview.github.io/?https://github.com/syedaaroojfatimarizvi/python-cli-task-manager/blob/main/Daily%20Canvas_%20Task%20Manager%20Preview.html"><img src="https://img.shields.io/badge/Open%20Web%20UI%20Preview-7761A8?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Open Web UI Preview" height="44"></a>
</p>

# Project Studio: CLI Task Manager

## 1. Project Title and Overview

**Project Studio: CLI Task Manager** is a command-line project written in pure Python (no external libraries).
It helps a user organise daily tasks and measure progress. The repository contains **two independent programs**:

| Program | File | Purpose |
|---------|------|---------|
| Program 1 | `task_manager.py` | Interactive, menu-based task manager (add, view, search, update, delete, filter, count) |
| Program 2 | `task_summary_analyzer.py` | Collects task data and prints a summary and progress report |

Every task belongs to one of four categories (`Study`, `Work`, `Personal`, `Health`) and has one of two statuses (`Pending`, `Completed`).

### Repository structure

```
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── banner.svg                (animated banner)
├── Daily Canvas_ Task Manager Preview.html   (optional Web UI preview, open in a browser)
└── assets/
    ├── program1-demo.svg     (animated demo of Program 1)
    ├── program2-demo.svg     (animated demo of Program 2)
    ├── test-results.svg      (animated test summary)
    └── preview-button.svg    (button image)
```

### Animated overview

![Program 1 demo](assets/program1-demo.svg)

![Program 2 demo](assets/program2-demo.svg)

![Test results](assets/test-results.svg)

### Web UI Preview (optional extra)

`Daily Canvas_ Task Manager Preview.html` is a visual **preview** of how the same task manager could look as a web app (the "Daily Canvas" dashboard). It is a design showcase only; the graded programs are still the two Python files above.

- **Open online:** click the **Open Web UI Preview** button at the top of this README (opens the page rendered in the browser instead of showing the code).
- **Open locally:** download the repository and double-click `Daily Canvas_ Task Manager Preview.html` (no installation needed).
- **What it shows:** add, view, search, update status, delete, filter by category (Study, Work, Personal, Health) and a progress report, using sample data. Changes live only in the browser page.

## 2. Description of Both Programs

### Program 1: `task_manager.py` (CLI Task Manager)

A menu is displayed repeatedly until the user chooses **Exit**. Invalid menu choices never crash the program.

| Menu option | What it does |
|-------------|--------------|
| 1. Add a New Task | Asks for title and description (empty or spaces-only values are rejected and re-asked), lets the user pick a category by number or name, assigns a unique ID and sets the status to `Pending`. |
| 2. Display All Tasks | Shows ID, title, description, category and status of every task, or `No tasks available.` |
| 3. Search for a Task | Search by **task ID** or by **title** (case-insensitive, partial match). Shows the matching task details or a "not found" message. |
| 4. Update Task Status | Validates the ID, then lets the user choose `Pending` or `Completed` (invalid selections are re-asked). |
| 5. Delete a Task | Deletes by ID and prints a confirmation; invalid or unavailable IDs are handled with a message. |
| 6. Display Tasks by Category | Shows only the tasks of the chosen category. |
| 7. Count Tasks | Shows total, pending and completed counts. |
| 8. Exit | Ends the program. |

Design notes:
- Task IDs start at 1 and always increase; the ID of a deleted task is **never reused**, so IDs stay unique.
- Tasks live in memory only (they are not saved to a file), exactly as the assignment describes.
- If the input stream ends unexpectedly (Ctrl+D / Ctrl+C) the program exits with a polite message instead of a traceback.

### Program 2: `task_summary_analyzer.py` (Task Summary and Progress Analyzer)

A separate program that **collects its own data** and does not use or import anything from Program 1.

1. Asks how many tasks to analyze (a whole number, `0` or more; anything else is rejected and re-asked).
2. For each task asks for the title (cannot be empty), the category (`Study`, `Work`, `Personal`, `Health`) and the status (`Pending`, `Completed`). Input is trimmed and case-insensitive (`work` becomes `Work`).
3. Stores the tasks in a list of dictionaries.
4. Prints a report with: total tasks, completed tasks, pending tasks, tasks per category, completion percentage (one decimal place), and the list of pending and completed tasks.
5. If the user enters `0` tasks, a friendly message is shown and no division by zero can occur.

## 3. Python Concepts Used

| Concept | How it is used |
|---------|----------------|
| Variables and data types | `str`, `int`, `float`, `bool`, `list`, `tuple`, `dict` for titles, IDs, percentages and task records |
| Input and output | `input()` for all user data, `print()` for menus, messages and reports |
| Conditional statements | `if` / `elif` / `else` for the menu, validation and message selection |
| Loops | `while True` for the menu and re-asking invalid input; `for` for searching, filtering, counting and printing |
| Functions and parameters | Small single-purpose functions such as `add_task()`, `show_task(task)`, `choose_option(label, options)`, `generate_report(task_list)` |
| Return values | `find_task_by_id()` returns a task or `None`; `calculate_completion_percentage()` returns a `float`; `parse_whole_number()` returns an `int` or `None` |
| Local and global scope | Global `tasks` list and `next_task_id` counter in Program 1 (`global next_task_id` inside `add_task()`); everything else uses local variables |
| String handling | `.strip()` to clean input, `.title()` to normalise categories and statuses, `.lower()` for case-insensitive title search, `.join()` for messages |
| Lists and list operations | `.append()` to add tasks, `.remove()` to delete a task, `len()` for counts |
| Tuples | `CATEGORIES = ("Study", "Work", "Personal", "Health")` and `STATUSES = ("Pending", "Completed")` are fixed tuples |
| Searching and filtering | Loops that compare IDs, search titles and build filtered lists (by category or status) |
| Validation and error handling | Empty values rejected, ID and count must be whole numbers, categories/statuses checked against the tuples, `try`/`except` for end of input |
| Formatted output | f-strings such as `f"Completion percentage : {percentage:.1f}%"` |

## 4. How to Run Both Programs

**Requirements:** Python 3.7 or newer. No packages need to be installed. (Tested with Python 3.12.3.)

```bash
# 1. Clone the repository
git clone https://github.com/syedaaroojfatimarizvi/python-cli-task-manager.git
cd python-cli-task-manager

# 2. Run Program 1: CLI Task Manager
python3 task_manager.py

# 3. Run Program 2: Task Summary and Progress Analyzer (separately)
python3 task_summary_analyzer.py
```

On Windows use `python` (or `py`) instead of `python3`. Each program can be run on its own; they do not depend on each other.

## 5. Sample Input and Output

The transcripts below were produced by actually running the programs. Text after a prompt is what the user typed.
In Program 1 the menu is shown only once here to keep the transcript short; the real program prints it every time.

### Program 1: `task_manager.py`

Input sequence: `1` (add) → `Finish Python project` → `Complete both programs and README` → `Study` → `1` (add) → `Buy groceries` → `Milk, eggs and bread` → `Personal` → `4` (update) → `1` → `Completed` → `2` (display all) → `3` (search) → `2` (by title) → `finish` → `7` (count) → `8` (exit)

```text
Welcome to the CLI Task Manager!

========================================
        PROJECT STUDIO: TASK MANAGER
========================================
1. Add a New Task
2. Display All Tasks
3. Search for a Task
4. Update Task Status
5. Delete a Task
6. Display Tasks by Category
7. Count Tasks
8. Exit
Enter your choice (1-8): 1

--- Add a New Task ---
Enter task title: Finish Python project
Enter task description: Complete both programs and README
Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter category number or name: Study
Task added successfully with ID 1 (Status: Pending).

[... main menu is displayed again ...]
Enter your choice (1-8): 1

--- Add a New Task ---
Enter task title: Buy groceries
Enter task description: Milk, eggs and bread
Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter category number or name: Personal
Task added successfully with ID 2 (Status: Pending).

[... main menu is displayed again ...]
Enter your choice (1-8): 4

--- Update Task Status ---
Enter the ID of the task to update: 1
Current status of 'Finish Python project': Pending
Select a status:
  1. Pending
  2. Completed
Enter status number or name: Completed
Task 1 status updated to Completed.

[... main menu is displayed again ...]
Enter your choice (1-8): 2

--- All Tasks ---
----------------------------------------
ID          : 1
Title       : Finish Python project
Description : Complete both programs and README
Category    : Study
Status      : Completed
----------------------------------------
ID          : 2
Title       : Buy groceries
Description : Milk, eggs and bread
Category    : Personal
Status      : Pending
----------------------------------------

[... main menu is displayed again ...]
Enter your choice (1-8): 3

--- Search for a Task ---
Search by:
  1. Task ID
  2. Task title
Enter your choice (1-2): 2
Enter the task title (or part of it): finish
1 matching task(s) found:
----------------------------------------
ID          : 1
Title       : Finish Python project
Description : Complete both programs and README
Category    : Study
Status      : Completed
----------------------------------------

[... main menu is displayed again ...]
Enter your choice (1-8): 7

--- Task Count ---
Total tasks     : 2
Pending tasks   : 1
Completed tasks : 1

[... main menu is displayed again ...]
Enter your choice (1-8): 8
Thank you for using the Task Manager. Goodbye!
```

### Program 2: `task_summary_analyzer.py`

```text
Welcome to the Task Summary and Progress Analyzer!
How many tasks do you want to analyze? 3

--- Task 1 of 3 ---
Task 1 - Enter task title: Revise chapter 4
Task 1 - Enter category (Study/Work/Personal/Health): Study
Task 1 - Enter status (Pending/Completed): Completed

--- Task 2 of 3 ---
Task 2 - Enter task title: Gym session
Task 2 - Enter category (Study/Work/Personal/Health): Health
Task 2 - Enter status (Pending/Completed): Pending

--- Task 3 of 3 ---
Task 3 - Enter task title: Submit report
Task 3 - Enter category (Study/Work/Personal/Health): Work
Task 3 - Enter status (Pending/Completed): Completed

========================================
          TASK SUMMARY REPORT
========================================
Total tasks           : 3
Completed tasks       : 2
Pending tasks         : 1
Completion percentage : 66.7%

Tasks in each category:
  Study    : 1
  Work     : 1
  Personal : 0
  Health   : 1

Pending tasks (1):
  1. Gym session [Health]

Completed tasks (2):
  1. Revise chapter 4 [Study]
  2. Submit report [Work]
========================================
```

## 6. Unit Cases & Test Cases with Test Results

**How the tests were run:** every test case was executed automatically. For each case the program file was copied alone into a fresh empty folder and run with the listed inputs fed through standard input (so it also proves each program works independently). The unit cases import the modules and call the functions directly. A test is marked **Pass** only if the program exited normally (no traceback) and every expected line appeared in the real output. Python version used: 3.12.3.

**Overall result: 67 of 67 tests passed (33 Program 1 test cases, 17 Program 2 test cases, 17 unit cases).**

Test types: *Valid* = normal use, *Invalid* = wrong input that must be rejected, *Boundary* = edge or limit situations.

### 6.1 Program 1 test cases (`task_manager.py`): 33/33 passed

| ID | Scenario | Type | Input (in order) | Expected Result | Actual Result | Status |
|----|----------|------|------------------|-----------------|---------------|--------|
| TM-01 | Add a valid task | Valid | `1 → Finish Report → Write final project report → 2 → 8` | Task is added with ID 1 and status Pending | Task added successfully with ID 1 (Status: Pending). | ✅ Pass |
| TM-02 | Empty task title is rejected, then re-asked | Invalid | `1 → ⟨empty⟩ → Real Title → Some description → 1 → 8` | Error shown for empty title; task saved after valid title | Task title cannot be empty. Please try again. ; Task added successfully with ID 1 (Status: Pending). | ✅ Pass |
| TM-03 | Title with only spaces is rejected | Boundary | `1 → ⟨spaces⟩ → Spaced Title → Some description → 1 → 8` | Whitespace-only title treated as empty | Task title cannot be empty. Please try again. ; Task added successfully with ID 1 (Status: Pending). | ✅ Pass |
| TM-04 | Empty task description is rejected | Invalid | `1 → Some Title → ⟨empty⟩ → Real description → 1 → 8` | Error shown for empty description; task saved afterwards | Task description cannot be empty. Please try again. ; Task added successfully with ID 1 (Status: Pending). | ✅ Pass |
| TM-05 | Invalid category name is rejected | Invalid | `1 → Some Title → Some description → Hobby → Health → 8` | Error for 'Hobby'; task saved with valid category | Invalid category. Please choose one of: Study, Work, Personal, Health. ; Task added successfully with ID 1 (Status: Pending). | ✅ Pass |
| TM-06 | Invalid category numbers 0 and 5 (out of range) | Boundary | `1 → T → D → 0 → 5 → Work → 2 → 8` | Both numbers rejected; Work accepted | Invalid category. Please choose one of: Study, Work, Personal, Health. ; Category    : Work | ✅ Pass |
| TM-07 | Category typed in lower case ('study') is accepted | Valid | `1 → T → D → study → 2 → 8` | Stored as Study | Category    : Study | ✅ Pass |
| TM-08 | Display all tasks when list is empty | Boundary | `2 → 8` | Message 'No tasks available.' | No tasks available. | ✅ Pass |
| TM-09 | Display all tasks (two tasks) | Valid | `1 → Task One → First → 1 → 1 → Task Two → Second → 3 → 2 → 8` | Both tasks listed with ID, title, description, category, status | Title       : Task One ; Title       : Task Two ; Status      : Pending | ✅ Pass |
| TM-10 | Search existing task by ID | Valid | `1 → Find Me → Search target → 2 → 3 → 1 → 1 → 8` | Task 1 details displayed | Task found: ; Title       : Find Me | ✅ Pass |
| TM-11 | Search existing task by partial title (case-insensitive) | Valid | `1 → Find Me → Search target → 2 → 3 → 2 → find → 8` | One matching task displayed | 1 matching task(s) found: ; Title       : Find Me | ✅ Pass |
| TM-12 | Search by ID that does not exist (99) | Invalid | `1 → Find Me → Search target → 2 → 3 → 1 → 99 → 8` | Message that task is not found | Task not found. No task with ID 99 exists. | ✅ Pass |
| TM-13 | Search by title that does not exist | Invalid | `1 → Find Me → Search target → 2 → 3 → 2 → zzz → 8` | Message that task is not found | Task not found. No task title matches 'zzz'. | ✅ Pass |
| TM-14 | Search by non-numeric ID ('abc') | Invalid | `3 → 1 → abc → 8` | Invalid ID message, no crash | Invalid ID. Please enter a positive whole number. | ✅ Pass |
| TM-15 | Invalid search option (7) | Invalid | `3 → 7 → 8` | Invalid search option message | Invalid search option. Please enter 1 or 2. | ✅ Pass |
| TM-16 | Empty search text for title search | Invalid | `3 → 2 → ⟨empty⟩ → 8` | Message that search text cannot be empty | Search text cannot be empty. | ✅ Pass |
| TM-17 | Search when no tasks exist | Boundary | `3 → 1 → 1 → 8` | Task not found message | Task not found. No task with ID 1 exists. | ✅ Pass |
| TM-18 | Update task status to Completed | Valid | `1 → Gym → Workout → 4 → 4 → 1 → 2 → 2 → 8` | Status updated and shown as Completed | Task 1 status updated to Completed. ; Status      : Completed | ✅ Pass |
| TM-19 | Update status with non-existing ID (99) | Invalid | `1 → Gym → Workout → 4 → 4 → 99 → 8` | Task not found message, status unchanged | Task not found. No task with ID 99 exists. | ✅ Pass |
| TM-20 | Update status with invalid ID format (-1) | Invalid | `1 → Gym → Workout → 4 → 4 → -1 → 8` | Invalid ID message | Invalid ID. Please enter a positive whole number. | ✅ Pass |
| TM-21 | Invalid status selection (9, Done) then valid (1) | Invalid | `1 → Gym → Workout → 4 → 4 → 1 → 9 → Done → 1 → 8` | Invalid status shown twice, then status accepted | Invalid status. Please choose one of: Pending, Completed. ; Task 1 status updated to Pending. | ✅ Pass |
| TM-22 | Delete an existing task | Valid | `1 → Old Task → To delete → 1 → 5 → 1 → 2 → 8` | Confirmation message; list is empty afterwards | deleted successfully. ; No tasks available. | ✅ Pass |
| TM-23 | Delete with non-existing ID (99); task remains | Invalid | `1 → Keep Me → Stay → 1 → 5 → 99 → 2 → 8` | Task not found message; Keep Me still listed | Task not found. No task with ID 99 exists. ; Title       : Keep Me | ✅ Pass |
| TM-24 | Delete with non-numeric ID ('abc') | Invalid | `5 → abc → 8` | Invalid ID message, no crash | Invalid ID. Please enter a positive whole number. | ✅ Pass |
| TM-25 | Delete when the task list is empty | Boundary | `5 → 1 → 8` | Task not found message | Task not found. No task with ID 1 exists. | ✅ Pass |
| TM-26 | Invalid menu options (abc, 0, 9, empty) | Invalid | `abc → 0 → 9 → ⟨empty⟩ → 8` | Invalid choice shown 4 times; program continues; exits on 8 | Invalid choice. Please enter a number between 1 and 8. ; Goodbye! | ✅ Pass |
| TM-27 | Exit the application immediately | Valid | `8` | Goodbye message and normal exit | Thank you for using the Task Manager. Goodbye! | ✅ Pass |
| TM-28 | Display tasks by category (Work only) | Valid | `1 → Work Item → W → 2 → 1 → Study Item → S → 1 → 6 → 2 → 8` | Only Work Item is shown | Tasks in the Work category: ; Title       : Work Item ; (unwanted text not shown) | ✅ Pass |
| TM-29 | Display tasks by category with no matching tasks | Boundary | `6 → 4 → 8` | Message that no tasks exist in Health | No tasks found in the Health category. | ✅ Pass |
| TM-30 | Count tasks (3 tasks, 1 completed) | Valid | `1 → A → a → 1 → 1 → B → b → 2 → 1 → C → c → 3 → 4 → 1 → 2 → 7 → 8` | Total 3, Pending 2, Completed 1 | Total tasks     : 3 ; Pending tasks   : 2 ; Completed tasks : 1 | ✅ Pass |
| TM-31 | Count tasks when list is empty | Boundary | `7 → 8` | Total 0, Pending 0, Completed 0 | Total tasks     : 0 ; Pending tasks   : 0 ; Completed tasks : 0 | ✅ Pass |
| TM-32 | Task IDs stay unique after a delete | Boundary | `1 → A → a → 1 → 1 → B → b → 2 → 5 → 2 → 1 → C → c → 3 → 8` | New task gets ID 3 (ID 2 is not reused) | Task added successfully with ID 3 (Status: Pending). | ✅ Pass |
| TM-33 | Input stream ends unexpectedly (Ctrl+D) | Boundary | `⟨no input / EOF⟩` | Polite exit message, no traceback | Input ended. Exiting Task Manager. Goodbye! | ✅ Pass |

### 6.2 Program 2 test cases (`task_summary_analyzer.py`): 17/17 passed

| ID | Scenario | Type | Input (in order) | Expected Result | Actual Result | Status |
|----|----------|------|------------------|-----------------|---------------|--------|
| SA-01 | Multiple valid tasks, mixture of statuses (2 of 3 completed) | Valid | `3 → Study notes → Study → Completed → Gym session → Health → Pending → Submit report → Work → Completed` | Total 3, Completed 2, Pending 1, 66.7% | Total tasks           : 3 ; Completed tasks       : 2 ; Pending tasks         : 1 ; Completion percentage : 66.7% | ✅ Pass |
| SA-02 | Zero tasks | Boundary | `0` | Friendly message, no crash or division error | No tasks entered. There is nothing to analyze. ; (unwanted text not shown) | ✅ Pass |
| SA-03 | Empty task title is rejected, then re-asked | Invalid | `1 → ⟨empty⟩ → Read book → Study → Pending` | Error for empty title; report still generated | Task title cannot be empty. Please try again. ; Total tasks           : 1 | ✅ Pass |
| SA-04 | Title with only spaces is rejected | Boundary | `1 → ⟨spaces⟩ → Read book → Study → Pending` | Whitespace-only title treated as empty | Task title cannot be empty. Please try again. ; Total tasks           : 1 | ✅ Pass |
| SA-05 | Invalid category ('Hobby') then valid | Invalid | `1 → Plan trip → Hobby → Personal → Pending` | Invalid category message; Personal accepted | Invalid category. Please enter one of: Study, Work, Personal, Health. ; Personal : 1 | ✅ Pass |
| SA-06 | Invalid status ('Done') then valid | Invalid | `1 → Plan trip → Personal → Done → Completed` | Invalid status message; Completed accepted | Invalid status. Please enter one of: Pending, Completed. ; Completed tasks       : 1 | ✅ Pass |
| SA-07 | All tasks completed (100% completion) | Boundary | `2 → A → Study → Completed → B → Work → Completed` | Completion 100.0%, no pending tasks | Completion percentage : 100.0% ; Pending tasks (0): | ✅ Pass |
| SA-08 | All tasks pending (0% completion) | Boundary | `2 → A → Study → Pending → B → Work → Pending` | Completion 0.0%, no completed tasks | Completion percentage : 0.0% ; Completed tasks (0): | ✅ Pass |
| SA-09 | Even mixture (1 of 2 completed = 50%) | Valid | `2 → A → Study → Completed → B → Work → Pending` | Completion 50.0% | Completion percentage : 50.0% | ✅ Pass |
| SA-10 | Multiple tasks in the same category (3 Work tasks) | Valid | `3 → A → Work → Pending → B → work → Completed → C → WORK → Pending` | Work count is 3, other categories 0 | Work     : 3 ; Study    : 0 ; Health   : 0 | ✅ Pass |
| SA-11 | Invalid task counts (abc, -3, empty, 2.5) then 1 | Invalid | `abc → -3 → ⟨empty⟩ → 2.5 → 1 → A → Study → Pending` | Each invalid count rejected; 1 accepted | Invalid input. Please enter a whole number (0 or more). ; Input cannot be empty. Please enter a whole number. ; Total tasks           : 1 | ✅ Pass |
| SA-12 | Single task completed (boundary 100%) | Boundary | `1 → Only task → Health → Completed` | Completion 100.0% | Completion percentage : 100.0% | ✅ Pass |
| SA-13 | Rounding: 1 of 3 completed | Boundary | `3 → A → Study → Completed → B → Work → Pending → C → Health → Pending` | Completion 33.3% | Completion percentage : 33.3% | ✅ Pass |
| SA-14 | Lists of pending and completed tasks are shown | Valid | `2 → Buy milk → Personal → Pending → Pay fees → Work → Completed` | Each task appears in the correct list | 1. Buy milk [Personal] ; 1. Pay fees [Work] | ✅ Pass |
| SA-15 | Input with extra spaces and mixed case ('  sTuDy ', ' completed ') | Boundary | `1 → Revise →   sTuDy  →   completed ` | Cleaned and accepted as Study / Completed | Study    : 1 ; Completed tasks       : 1 | ✅ Pass |
| SA-16 | Input stream ends unexpectedly (Ctrl+D) | Boundary | `2 → Half task` | Polite exit message, no traceback | Input ended. Exiting Task Analyzer. Goodbye! ; (unwanted text not shown) | ✅ Pass |
| SA-17 | Large task count (25 tasks) | Boundary | `25 → Task 1 → Study → Completed → Task 2 → Study → Completed → Task 3 → Study → Completed → Task 4 → Study → Completed → Task 5 → Study → Pending → Ta …` | Total 25, Completed 20, Pending 5, 80.0% | Total tasks           : 25 ; Completed tasks       : 20 ; Completion percentage : 80.0% | ✅ Pass |

### 6.3 Unit cases: 17/17 passed

| ID | Scenario | Type | Input (in order) | Expected Result | Actual Result | Status |
|----|----------|------|------------------|-----------------|---------------|--------|
| UT-01 | parse_whole_number('5') | Valid | function call | 5 | returned 5 | ✅ Pass |
| UT-02 | parse_whole_number('0') | Boundary | function call | 0 | returned 0 | ✅ Pass |
| UT-03 | parse_whole_number('-1') | Invalid | function call | None | returned None | ✅ Pass |
| UT-04 | parse_whole_number('abc') | Invalid | function call | None | returned None | ✅ Pass |
| UT-05 | parse_whole_number('') | Boundary | function call | None | returned None | ✅ Pass |
| UT-06 | parse_whole_number('2.5') | Invalid | function call | None | returned None | ✅ Pass |
| UT-07 | parse_whole_number('1_0') | Invalid | function call | None | returned None | ✅ Pass |
| UT-08 | find_task_by_id for existing and missing ID | Valid | function call | task for 7, None for 8 | find_task_by_id(7) returned the task, find_task_by_id(8) returned None | ✅ Pass |
| UT-09 | CATEGORIES and STATUSES are tuples with required values | Valid | function call | Tuples with 4 and 2 items | ('Study', 'Work', 'Personal', 'Health') / ('Pending', 'Completed') | ✅ Pass |
| UT-10 | calculate_completion_percentage(0, 0) | Boundary | function call | 0.0 (no ZeroDivisionError) | returned 0.0 | ✅ Pass |
| UT-11 | calculate_completion_percentage(3, 3) | Boundary | function call | 100.0 | returned 100.0 | ✅ Pass |
| UT-12 | calculate_completion_percentage(0, 4) | Boundary | function call | 0.0 | returned 0.0 | ✅ Pass |
| UT-13 | calculate_completion_percentage(1, 3) | Valid | function call | 33.33 (approx.) | returned 33.33333333333333 | ✅ Pass |
| UT-14 | count_by_category on 3 sample tasks | Valid | function call | Work 2, Health 1, others 0 | returned {'Study': 0, 'Work': 2, 'Personal': 0, 'Health': 1} | ✅ Pass |
| UT-15 | filter_by_status returns only matching tasks | Valid | function call | 1 pending, 2 completed | 1 pending, 2 completed returned | ✅ Pass |
| UT-16 | count_by_category on an empty list | Boundary | function call | All four categories 0 | returned {'Study': 0, 'Work': 0, 'Personal': 0, 'Health': 0} | ✅ Pass |
| UT-17 | task_summary_analyzer.py does not import task_manager | Valid | function call | No dependency on Program 1 | no import of task_manager found | ✅ Pass |

## 7. Author Details

| Field | Details |
|-------|---------|
| Name | Syeda Arooj Fatima Rizvi |
| GitHub Username | syedaaroojfatimarizvi |
| GitHub Repository URL | https://github.com/syedaaroojfatimarizvi/python-cli-task-manager |
| Email Address | aroojrizvidev@gmail.com |
