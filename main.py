# main.py

import argparse
from task_manager import TaskManager

def main():
    parser = argparse.ArgumentParser(description="📝 TaskMaster - Simple CLI Task Manager")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add Task
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Title of the task")
    add_parser.add_argument("--due", type=str, help="Due date (YYYY-MM-DD)", default=None)
    add_parser.add_argument("--priority", type=str, choices=["low", "medium", "high"], default="medium")

    # List Tasks
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument("--filter", choices=["all", "pending", "done"], default="all", help="Filter tasks")

    # Mark Task as Complete
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("task_id", type=int, help="ID of the task to mark as complete")

    # Delete Task
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="ID of the task to delete")

    args = parser.parse_args()
    manager = TaskManager()

    # Handle commands
    if args.command == "add":
        manager.add_task(args.title, args.due, args.priority)
    elif args.command == "list":
        manager.list_tasks(args.filter)
    elif args.command == "complete":
        manager.mark_complete(args.task_id)
    elif args.command == "delete":
        manager.delete_task(args.task_id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
