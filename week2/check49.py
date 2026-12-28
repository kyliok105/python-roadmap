from task49 import Task, task_from_dict


def show_error(func, expected):
    try:
        func()
    except ValueError as error:
        print(error, "| ожидается:", expected)
    else:
        print("ошибки не было | ожидается:", expected)


t = Task(1, "  Купить хлеб ", 2)
print(t.id, t.title, t.priority, t.done, "| ожидается 1 Купить хлеб 2 False")
print(t, "| ожидается [ ] 1. Купить хлеб (приоритет 2)")
print(repr(t), "| ожидается Task(id=1, title='Купить хлеб', priority=2, done=False)")
print([Task(7, "A", 1)], "| ожидается [Task(id=7, title='A', priority=1, done=False)]")
print(t.mark_done(), t.done, "| ожидается None True")
print(t, "| ожидается [x] 1. Купить хлеб (приоритет 2)")
print(t.to_dict(), "| ожидается {'id': 1, 'title': 'Купить хлеб', 'priority': 2, 'done': True}")
print(Task(5, "X", 1, True), "| ожидается [x] 5. X (приоритет 1)")

a = Task(1, "A", 1)
b = Task(2, "B", 2)
a.mark_done()
print(a.done, b.done, "| ожидается True False (у объектов своё состояние)")
print(Task(1, "A", 1) == Task(1, "A", 1), "| ожидается False (сравнение по личности)")

copy = task_from_dict(t.to_dict())
print(copy.to_dict() == t.to_dict(), copy is t, "| ожидается True False")

show_error(lambda: Task(1, "   ", 1), "название не может быть пустым")
show_error(lambda: Task(1, "X", 0), "приоритет должен быть от 1 до 3")
show_error(lambda: Task(1, "X", 4), "приоритет должен быть от 1 до 3")
show_error(lambda: Task(1, "", 9), "название не может быть пустым")
show_error(lambda: task_from_dict({"id": 1, "title": "X"}), "неверные данные задачи")
show_error(lambda: task_from_dict({}), "неверные данные задачи")
show_error(lambda: task_from_dict(None), "неверные данные задачи")
show_error(lambda: task_from_dict({"id": 1, "title": "", "priority": 1, "done": False}), "название не может быть пустым")