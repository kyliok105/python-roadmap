class Task:
    """Одна задача."""

    def __init__(self, task_id, title, priority, done=False):
        title = title.strip()
        if title == "":
            raise ValueError("название не может быть пустым")
        if priority < 1 or priority > 3:
            raise ValueError("приоритет должен быть от 1 до 3")
        self.id = task_id
        self.title = title
        self.priority = priority
        self.done = done

    def mark_done(self):
        self.done = True

    def to_dict(self):
        return {"id": self.id, "title": self.title, "priority": self.priority, "done": self.done}

    def __str__(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.id}. {self.title} (приоритет {self.priority})"

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title!r}, priority={self.priority}, done={self.done})"

def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)

def task_from_dict(data):
    if not isinstance(data, dict) or not all(key in data for key in ("id", "title", "priority", "done")):
        raise ValueError("неверные данные задачи")
    if (not is_int(data["id"]) or not is_int(data["priority"]) or not isinstance(data["title"], str) or not isinstance(data["done"], bool)):
        raise ValueError("неверные данные задачи")
    return Task(data["id"], data["title"], data["priority"], data["done"])