from models import Task, task_from_dict
from storage import load_data, save_data


class TaskManager:
    """Хранит задачи и управляет ими."""

    def __init__(self):
        self.tasks = []

    def next_id(self):
        if self.tasks == []:
            return 1
        return max(task.id for task in self.tasks) + 1

    def get(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add(self, title, priority):
        task = Task(self.next_id(), title, priority)
        self.tasks.append(task)
        return task

    def mark_done(self, task_id):
        task = self.get(task_id)
        if task is None:
            return False
        task.done = True
        return True

    def delete(self, task_id):
        task = self.get(task_id)
        if task is None:
            return False
        self.tasks.remove(task)
        return True

    def filter_tasks(self, status="all", priority=None, word=""):
        new = []
        if status not in ("all", "done", "pending"):
            raise ValueError("неизвестный статус")
        for task in self.tasks:
            if status == "done" and not task.done:
                continue
            elif status == "pending" and task.done:
                continue
            else:
                if priority is not None and task.priority != priority:
                    continue
                if word.lower() not in task.title.lower():
                    continue
                new.append(task)
        return new


    def sort_tasks(self, by="id", tasks=None):
        if by not in ("id", "priority", "title", "pending_first"):
            raise ValueError("неизвестный способ сортировки")
        source = self.tasks if tasks is None else tasks
        if by == "id":
            return sorted(source, key=lambda task: task.id)
        elif by == "priority":
            return sorted(source, key=lambda task: task.priority)
        elif by == "title":
            return sorted(source, key=lambda task: task.title.lower())
        elif by == "pending_first":
            return sorted(source, key=lambda task: (task.done, task.priority))


    def to_list(self):
        return [task.to_dict() for task in self.tasks]

    def __len__(self):
        return len(self.tasks)

    def add_existing(self, task):
        if self.get(task.id) is not None:
            return False
        self.tasks.append(task)
        return True

def save_manager(manager, filename):
    save_data(manager.to_list(), filename)

def load_manager(filename):
    data = load_data(filename)
    manager = TaskManager()
    skipped = 0
    if not isinstance(data, list):
        return manager, 0
    for item in data:
        try:
            task = task_from_dict(item)
        except ValueError:
            skipped += 1
        else:
            if not manager.add_existing(task):
                skipped += 1
    return manager, skipped