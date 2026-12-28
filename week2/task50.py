from task49 import Task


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


    def sort_tasks(self, by="id"):
        if by not in ("id", "priority", "title", "pending_first"):
            raise ValueError("неизвестный способ сортировки")
        if by == "id":
            return sorted(self.tasks, key=lambda task: task.id)
        elif by == "priority":
            return sorted(self.tasks, key=lambda task: task.priority)
        elif by == "title":
            return sorted(self.tasks, key=lambda task: task.title.lower())
        elif by == "pending_first":
            return sorted(self.tasks, key=lambda task: (task.done, task.priority))


    def to_list(self):
        return [task.to_dict() for task in self.tasks]

    def __len__(self):
        return len(self.tasks)