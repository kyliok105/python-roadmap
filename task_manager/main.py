from storage import load_data, save_data
from utils import read_int
from tasks import create_task, mark_done, delete_task, filter_tasks, sort_tasks

def format_task(task):
    mark = "x" if task["done"] else " "
    return f"[{mark}] {task['id']}. {task['title']} (приоритет {task['priority']})"

task_list = load_data("tasks.json")
if not isinstance(task_list, list):
    task_list = []

while True:
    print("\n1. Добавить задачу\n2. Показать все задачи\n3. Отметить выполненной\n4. Удалить задачу\n5. Фильтр и сортировка\n0. Выйти")
    choice = input("\nВыберите пункт: ")

    if choice == "1":
        title = input("Название: ")
        priority = read_int("Приоритет (1-3): ")
        try:
            create_task(task_list, title, priority)
        except ValueError as error:
            print(f"Ошибка: {error}")
        else:
            save_data(task_list, "tasks.json")
            print("Задача добавлена")

    elif choice == "2":
        if not task_list:
            print("Задач нет")
        else:
            sorted_tasks = sort_tasks(task_list)
            for task in sorted_tasks:
                print(format_task(task))

    elif choice == "3":
        task_id = read_int("Номер задачи: ")
        if mark_done(task_list, task_id):
            save_data(task_list, "tasks.json")
            print("Задача отмечена")
        else:
            print("Задача не найдена")

    elif choice == "4":
        task_id = read_int("Номер задачи: ")
        if delete_task(task_list, task_id):
            save_data(task_list, "tasks.json")
            print("Задача удалена")
        else:
            print("Задача не найдена")

    elif choice == "5":
        status = input("Статус (all/done/pending, Enter = all): ").strip()
        priority_text = input("Приоритет (1-3, Enter = любой): ").strip()
        word = input("Слово в названии (Enter = любое): ").strip()
        by = input("Сортировка (id/priority/title/pending_first, Enter = id): ").strip()

        if status == "":
            status = "all"
        if by == "":
            by = "id"

        priority = None
        if priority_text != "":
            try:
                priority = int(priority_text)
            except ValueError:
                print("Ошибка: приоритет должен быть числом")
                continue

        try:
            found = sort_tasks(filter_tasks(task_list, status, priority, word), by)
        except ValueError as error:
            print(f"Ошибка: {error}")
            continue

        if not found:
            print("Ничего не найдено")
        else:
            for task in found:
                print(format_task(task))

    elif choice == "0":
        print("До свидания!")
        break
    else:
        print("Неизвестная команда")
