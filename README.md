# 📝 TaskMaster - Python CLI Task Manager

A simple command-line based task manager written in Python. Add, list, complete, and delete tasks, with support for priorities and due dates. Tasks are saved locally in a JSON file.

## 🚀 Features

- ✅ Add tasks with title, priority, and optional due date
- 📋 View tasks (filter: all, pending, done)
- ✅ Mark tasks as complete
- 🗑️ Delete tasks
- 💾 Persistent storage in `tasks.json`

## 📦 Requirements

- Python 3.7+

## 📂 Usage

Run from terminal:

```bash
# Add a task
python main.py add "Finish project" --due 2025-09-30 --priority high

# List all tasks
python main.py list

# Mark a task complete
python main.py complete 1

# Delete a task
python main.py delete 1