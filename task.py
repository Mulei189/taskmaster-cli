# task.py

import datetime
from typing import Optional

class Task:
    def __init__(self, id: int, title: str, due_date: Optional[str] = None,
                 priority: str = "medium", status: str = "pending"):
        self.id = id
        self.title = title
        self.priority = priority
        self.status = status  # "pending" or "done"

        if due_date:
            try:
                self.due_date = datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
            except ValueError:
                raise ValueError("Due date must be in YYYY-MM-DD format.")
        else:
            self.due_date = None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "due_date": self.due_date.strftime("%Y-%m-%d") if self.due_date else None,
            "priority": self.priority,
            "status": self.status
        }

    @staticmethod
    def from_dict(data: dict):
        return Task(
            id=data["id"],
            title=data["title"],
            due_date=data.get("due_date"),
            priority=data.get("priority", "medium"),
            status=data.get("status", "pending")
        )

    def __str__(self):
        due = f" | Due: {self.due_date}" if self.due_date else ""
        return f"[{self.id}] {self.title} | Priority: {self.priority} | Status: {self.status}{due}"
