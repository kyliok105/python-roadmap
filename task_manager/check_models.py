import os
from models import Task
from manager import TaskManager, load_manager, save_manager


def ids(lst):
    return [t.id for t in lst]


def show_error(func, expected):
    try:
        func()
    except ValueError as error:
        print(error, "| ожидается:", expected)
    else:
        print("ошибки не было | ожидается:", expected)


print("--- add_existing ---")
m = TaskManager()
print(m.add_existing(Task(5, "Пять", 1)), ids(m.tasks), "| ожидается True [5]")
print(m.add_existing(Task(5, "Дубликат", 2)), ids(m.tasks), "| ожидается False [5]")
print(m.add_existing(Task(2, "Два", 3)), ids(m.tasks), "| ожидается True [5, 2]")
print(m.next_id(), "| ожидается 6")
print(m.add("Новая", 1).id, "| ожидается 6")

print("--- load_manager ---")
m, skipped = load_manager("good_tasks.json")
print(ids(m.tasks), skipped, "| ожидается [1, 2] 0")
print(m.get(2), "| ожидается [x] 2. Сдать отчёт (приоритет 1)")

m, skipped = load_manager("mixed_tasks.json")
print(ids(m.tasks), skipped, "| ожидается [1, 2, 7] 5")
print(m.next_id(), "| ожидается 8")
print(m.get(2).title, "| ожидается Сдать отчёт")

for name in ("not_list.json", "empty_list.json", "broken_tasks.json", "nofile.json"):
    m, skipped = load_manager(name)
    print(name, len(m), skipped, "| ожидается 0 0")

print("--- save_manager ---")
m, skipped = load_manager("mixed_tasks.json")
m.mark_done(1)
save_manager(m, "out_tasks.json")
m2, skipped2 = load_manager("out_tasks.json")
print(ids(m2.tasks), skipped2, "| ожидается [1, 2, 7] 0")
print(m2.get(1).done, "| ожидается True")
print(m2.to_list() == m.to_list(), "| ожидается True")
os.remove("out_tasks.json")

print("--- sort_tasks с готовым списком ---")
m, _ = load_manager("good_tasks.json")
m.add("Купить молоко", 1)
print(ids(m.sort_tasks("id")), "| ожидается [1, 2, 3]")
print(ids(m.sort_tasks("title", m.filter_tasks(priority=1))), "| ожидается [3, 2]")
print(ids(m.sort_tasks("title", [])), "| ожидается [] (а не все задачи)")
print(ids(m.sort_tasks("id", m.filter_tasks(word="нет"))), "| ожидается []")
show_error(lambda: m.sort_tasks("xxx", []), "неизвестный способ сортировки")
show_error(lambda: m.sort_tasks("xxx"), "неизвестный способ сортировки")
print(ids(m.tasks), "| ожидается [1, 2, 3], исходный список не изменился")