# task_manager.py

from task import Task
import storage

class TaskManager:
    def __init__(self):
        self.tasks = storage.load_tasks()
        self.next_id = self._get_next_id()

    def _get_next_id(self):
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title, due_date=None, priority="medium"):
        task = Task(self.next_id, title, due_date, priority)
        self.tasks.append(task)
        storage.save_tasks(self.tasks)
        print(f"✅ Task added: {task}")

        self.next_id += 1

    def list_tasks(self, filter_type="all"):
        print("📋 Task List:")
        filtered = self._filter_tasks(filter_type)

        if not filtered:
            print("No tasks found.")
            return

        for task in filtered:
            print(task)

    def _filter_tasks(self, filter_type):
        if filter_type == "all":
            return self.tasks
        return [task for task in self.tasks if task.status == filter_type]

    def mark_complete(self, task_id):
        task = self._find_task_by_id(task_id)
        if task:
            if task.status == "done":
                print("⚠️ Task is already marked as complete.")
            else:
                task.status = "done"
                storage.save_tasks(self.tasks)
                print(f"✅ Task marked as complete: {task}")
        else:
            print(f"❌ Task with ID {task_id} not found.")

    def delete_task(self, task_id):
        task = self._find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            storage.save_tasks(self.tasks)
            print(f"🗑️ Task deleted: {task}")
        else:
            print(f"❌ Task with ID {task_id} not found.")

    def _find_task_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
