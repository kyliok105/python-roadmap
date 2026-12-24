def mark_done(tasks, task_id):
    """Ставит done = True задаче с таким id.

    Возвращает True, если задача найдена, иначе False.
    """
    pass

def delete_task(tasks, task_id):
    """Удаляет задачу с таким id.

    Возвращает True, если задача найдена, иначе False.
    """
    pass

def filter_tasks(tasks, status="all", priority=None, word=""):
    """Возвращает новый список.

    status принимает "all", "done" или "pending".

    priority, если не None, оставляет только задачи с этим приоритетом.

    word, если не пустой, оставляет задачи, в названии которых он встречается (без учёта регистра)
    """
    pass

def sort_tasks(tasks, by="id"):
    """Возвращает новый отсортированный список.
    by принимает "id", "priority", "title" (без учёта регистра) или "pending_first".
    """
    pass

def next_id(tasks):
    if not tasks:
        return 1
    else:
        return max([task["id"] for task in tasks]) + 1

def create_task(tasks, title, priority):
    title = title.strip()
    if title == "":
        raise ValueError("название не может быть пустым")
    if not 1 <= priority <= 3:
        raise ValueError("приоритет должен быть от 1 до 3")
    task = {"id": next_id(tasks), "title": title, "priority": priority, "done": False}
    tasks.append(task)
    return task

if __name__ == "__main__":
    print(next_id([]))
    print(next_id([{"id": 1}]))
    print(next_id([{"id": 1}, {"id": 3}]))
    print(next_id([{"id": 5}, {"id": 2}]))

    tasks = []
    print(create_task(tasks, "  Купить хлеб ", 2))
    print(create_task(tasks, "Сдать отчёт", 1))
    print(len(tasks))

    try:
        create_task(tasks, "   ", 1)
    except ValueError as error:
        print(error)
    print(len(tasks))

    try:
        create_task(tasks, "X", 0)
    except ValueError as error:
        print(error)
    print(len(tasks))

    try:
        create_task(tasks, "X", 4)
    except ValueError as error:
        print(error)
    print(len(tasks))

    try:
        create_task(tasks, "", 9)
    except ValueError as error:
        print(error)
    print(len(tasks))
