"""R1: a list of tasks that can be added, completed and listed."""
from dataclasses import dataclass, field
from itertools import count

_ids = count(1)


@dataclass
class Task:
    title: str
    done: bool = False
    id: int = field(default_factory=lambda: next(_ids))


class TaskList:
    def __init__(self):
        self.tasks = {}

    def add(self, title):
        title = title.strip()
        if not title:
            raise ValueError("a task needs a title")
        task = Task(title)
        self.tasks[task.id] = task
        return task

    def complete(self, task_id):
        if task_id not in self.tasks:
            raise KeyError(f"no task {task_id}")
        self.tasks[task_id].done = True
        return self.tasks[task_id]

    def open_tasks(self):
        return [t for t in self.tasks.values() if not t.done]
