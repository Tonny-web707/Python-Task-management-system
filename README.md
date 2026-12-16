# Python Task Management System

## Project Description

The Task Management System is a Python-based application that allows users to organize tasks, monitor their completion status, and track their overall progress.

This project was developed as part of the Python programming lab to demonstrate the use of functions, modules, packages, dictionaries, lists, and input validation.

## Features

- **Add Tasks:** Create new tasks with a title, description, and due date.
- **Mark Tasks as Complete:** Update the completion status of existing tasks.
- **View Pending Tasks:** Display all tasks that have not been completed.
- **Track Progress:** Calculate the percentage of completed tasks.
- **Input Validation:** Validate task titles, descriptions, and due dates.
- **Menu-Based Interface:** Navigate the application using a simple command-line menu.

## Technologies Used

- Python 3
- datetime module
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
task-management-system/
│
├── main.py
│
├── task_manager/
│   ├── __init__.py
│   ├── validation.py
│   └── task_utils.py
│
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Tonny-web707/Task-management-system.git
```

### 2. Navigate to the project directory

```bash
cd Task-management-system
```

### 3. Run the application

```bash
python3 main.py
```

## How to Use

After running the program, the following menu appears:

```text
========== TASK MANAGEMENT SYSTEM ==========

1. Add Task
2. Mark Task as Complete
3. View Pending Tasks
4. View Progress
5. Exit

Enter your choice (1-5):
```

Select an option by entering the corresponding number.

## Input Validation

The application validates:

- Task titles to ensure they are not empty.
- Task descriptions to ensure they are not empty.
- Due dates to ensure they follow the YYYY-MM-DD format and represent valid dates.

## Task Data Structure

Tasks are stored using a list of dictionaries.

Each task contains:

- `title`: Task name.
- `description`: Task details.
- `due_date`: Task deadline.
- `completed`: Boolean value indicating completion status.

## Progress Calculation

The application calculates task completion progress using:

```python
progress = (completed_tasks / len(tasks)) * 100
```

If there are no tasks, progress is returned as 0%.

## Testing

The application was tested for:

- Adding tasks successfully.
- Marking tasks as complete.
- Viewing pending tasks.
- Calculating task completion progress.
- Handling invalid task details.
- Handling invalid menu selections.

All implemented tests passed.

## Author

**Antoney Ndegwa**

GitHub: [Tonny-web707](https://github.com/Tonny-web707)

## License

This project was developed for completed for assessment for Python programming assessment on Task Management Systems.