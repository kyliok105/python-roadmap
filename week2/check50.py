from task50 import TaskManager


def ids(lst):
    return [t.id for t in lst]


def show_error(func, expected):
    try:
        func()
    except ValueError as error:
        print(error, "| ожидается:", expected)
    else:
        print("ошибки не было | ожидается:", expected)


m = TaskManager()
print(len(m), m.next_id(), "| ожидается 0 1")
print(m.add("  Купить хлеб ", 2), "| ожидается [ ] 1. Купить хлеб (приоритет 2)")
m.add("Сдать отчёт", 1)
m.add("Позвонить маме", 3)
m.add("Купить молоко", 1)
print(len(m), m.next_id(), "| ожидается 4 5")

show_error(lambda: m.add("   ", 1), "название не может быть пустым")
show_error(lambda: m.add("X", 7), "приоритет должен быть от 1 до 3")
print(len(m), "| ожидается 4, список не изменился")

print(m.mark_done(2), m.mark_done(99), "| ожидается True False")
print(m.get(2), "| ожидается [x] 2. Сдать отчёт (приоритет 1)")
print(m.get(99), "| ожидается None")

print("--- filter_tasks ---")
print(ids(m.filter_tasks()), "| ожидается [1, 2, 3, 4]")
print(ids(m.filter_tasks(status="done")), "| ожидается [2]")
print(ids(m.filter_tasks(status="pending")), "| ожидается [1, 3, 4]")
print(ids(m.filter_tasks(priority=1)), "| ожидается [2, 4]")
print(ids(m.filter_tasks(status="pending", priority=1)), "| ожидается [4]")
print(ids(m.filter_tasks(word="КУПИТЬ")), "| ожидается [1, 4]")
print(ids(m.filter_tasks(word="нет")), "| ожидается []")
print(m.filter_tasks() is m.tasks, "| ожидается False")
show_error(lambda: m.filter_tasks(status="xxx"), "неизвестный статус")

print("--- sort_tasks ---")
print(ids(m.sort_tasks()), "| ожидается [1, 2, 3, 4]")
print(ids(m.sort_tasks("priority")), "| ожидается [2, 4, 1, 3]")
print(ids(m.sort_tasks("title")), "| ожидается [4, 1, 3, 2]")
print(ids(m.sort_tasks("pending_first")), "| ожидается [4, 1, 3, 2]")
show_error(lambda: m.sort_tasks("xxx"), "неизвестный способ сортировки")
print(ids(m.tasks), "| ожидается [1, 2, 3, 4], порядок не изменился")

print("--- delete и id ---")
print(m.delete(3), m.delete(99), "| ожидается True False")
print(ids(m.tasks), m.next_id(), "| ожидается [1, 2, 4] 5")
print(m.add("Новая", 1).id, "| ожидается 5")
print(m.to_list()[:2], "| ожидается [{'id': 1, 'title': 'Купить хлеб', 'priority': 2, 'done': False}, {'id': 2, 'title': 'Сдать отчёт', 'priority': 1, 'done': True}]")