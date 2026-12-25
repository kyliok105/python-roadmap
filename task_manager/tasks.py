def mark_done(tasks, task_id):
    """Ставит done = True задаче с таким id.

    Возвращает True, если задача найдена, иначе False.
    """
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False

def delete_task(tasks, task_id):
    """Удаляет задачу с таким id.

    Возвращает True, если задача найдена, иначе False.
    """
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False

def filter_tasks(tasks, status="all", priority=None, word=""):
    """Возвращает новый список.

    status принимает "all", "done" или "pending".

    priority, если не None, оставляет только задачи с этим приоритетом.

    word, если не пустой, оставляет задачи, в названии которых он встречается (без учёта регистра)
    """
    if status not in ("all", "done", "pending"):
        raise ValueError("неизвестный статус")

    result = list(tasks)

    if status == "done":
        result = [task for task in result if task["done"]]
    elif status == "pending":
        result = [task for task in result if not task["done"]]
    if priority is not None:
        result = [task for task in result if task["priority"] == priority]
    if word:
        result = [task for task in result if word.lower() in task["title"].lower()]
    return result

def sort_tasks(tasks, by="id"):
    """Возвращает новый отсортированный список.
    by принимает "id", "priority", "title" (без учёта регистра) или "pending_first".
    """
    if by == "id":
        return sorted(tasks, key=lambda task: task["id"])
    elif by == "priority":
        return sorted(tasks, key=lambda task: task["priority"])
    elif by == "title":
        return sorted(tasks, key=lambda task: task["title"].lower())
    elif by == "pending_first":
        return sorted(tasks, key=lambda task: (task["done"], task["priority"]))
    else:
        raise ValueError("неизвестный способ сортировки")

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
    def make_tasks():
        return [
            {"id": 1, "title": "Купить хлеб", "priority": 2, "done": False},
            {"id": 2, "title": "Сдать отчёт", "priority": 1, "done": True},
            {"id": 3, "title": "Позвонить маме", "priority": 3, "done": False},
            {"id": 4, "title": "Купить молоко", "priority": 1, "done": False},
        ]

    def ids(lst):
        return [t["id"] for t in lst]

    print("--- filter_tasks ---")
    print(ids(filter_tasks(make_tasks())), "| ожидается [1, 2, 3, 4]")
    print(ids(filter_tasks(make_tasks(), status="done")), "| ожидается [2]")
    print(ids(filter_tasks(make_tasks(), status="pending")), "| ожидается [1, 3, 4]")
    print(ids(filter_tasks(make_tasks(), priority=1)), "| ожидается [2, 4]")
    print(ids(filter_tasks(make_tasks(), status="pending", priority=1)), "| ожидается [4]")
    print(ids(filter_tasks(make_tasks(), word="купить")), "| ожидается [1, 4]")
    print(ids(filter_tasks(make_tasks(), word="КУПИТЬ", priority=1)), "| ожидается [4]")
    print(ids(filter_tasks(make_tasks(), word="нет")), "| ожидается []")
    print(ids(filter_tasks(make_tasks(), priority=5)), "| ожидается []")
    print(filter_tasks([]), "| ожидается []")

    tasks = make_tasks()
    print(filter_tasks(tasks) is tasks, "| ожидается False")

    try:
        filter_tasks(make_tasks(), status="xxx")
    except ValueError as error:
        print(error, "| ожидается: неизвестный статус")

    print("--- sort_tasks ---")
    print(ids(sort_tasks(list(reversed(make_tasks())))), "| ожидается [1, 2, 3, 4]")
    print(ids(sort_tasks(make_tasks(), by="priority")), "| ожидается [2, 4, 1, 3]")
    print(ids(sort_tasks(make_tasks(), by="title")), "| ожидается [4, 1, 3, 2]")
    print(ids(sort_tasks(make_tasks(), by="pending_first")), "| ожидается [4, 1, 3, 2]")
    print(sort_tasks([]), "| ожидается []")

    tasks = make_tasks()
    sort_tasks(tasks, by="title")
    print(ids(tasks), "| ожидается [1, 2, 3, 4], исходный список не должен измениться")

    try:
        sort_tasks(make_tasks(), by="xxx")
    except ValueError as error:
        print(error, "| ожидается: неизвестный способ сортировки")

    # tasks = make_tasks()
    # print(mark_done(tasks, 1))
    # print(tasks[0]["done"])
    # tasks = make_tasks()
    # print(mark_done(tasks, 2))
    # tasks = make_tasks()
    # print(mark_done(tasks, 99))
    # tasks = make_tasks()
    # print(delete_task(tasks, 3))
    # print([t["id"] for t in tasks])
    # tasks = make_tasks()
    # print(delete_task(tasks, 99))
    # tasks = make_tasks()
    # print(delete_task([], 1))
    # delete_task(tasks, 2)
    # print(create_task(tasks, "Новая", 1))
    # print(next_id([]))
    # print(next_id([{"id": 1}]))
    # print(next_id([{"id": 1}, {"id": 3}]))
    # print(next_id([{"id": 5}, {"id": 2}]))
    #
    # tasks = []
    # print(create_task(tasks, "  Купить хлеб ", 2))
    # print(create_task(tasks, "Сдать отчёт", 1))
    # print(len(tasks))
    #
    # try:
    #     create_task(tasks, "   ", 1)
    # except ValueError as error:
    #     print(error)
    # print(len(tasks))
    #
    # try:
    #     create_task(tasks, "X", 0)
    # except ValueError as error:
    #     print(error)
    # print(len(tasks))
    #
    # try:
    #     create_task(tasks, "X", 4)
    # except ValueError as error:
    #     print(error)
    # print(len(tasks))
    #
    # try:
    #     create_task(tasks, "", 9)
    # except ValueError as error:
    #     print(error)
    # print(len(tasks))
