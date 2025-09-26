# storage.py

import json
import os
from task import Task

TASK_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []

    with open(TASK_FILE, "r") as f:
        try:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]
        except json.JSONDecodeError:
            print("⚠️ Corrupted tasks.json file. Starting with an empty task list.")
            return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        data = [task.to_dict() for task in tasks]
        json.dump(data, f, indent=4)
