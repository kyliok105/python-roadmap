from utils import read_int
from manager import load_manager, save_manager


manager, skipped = load_manager("tasks.json")
if skipped > 0:
    print(f"Пропущено повреждённых записей: {skipped}")

while True:
    print("\n1. Добавить задачу\n2. Показать все задачи\n3. Отметить выполненной\n4. Удалить задачу\n5. Фильтр и сортировка\n0. Выйти")
    choice = input("\nВыберите пункт: ")

    if choice == "1":
        title = input("Название: ")
        priority = read_int("Приоритет (1-3): ")
        try:
            manager.add(title, priority)
        except ValueError as error:
            print(f"Ошибка: {error}")
        else:
            save_manager(manager, "tasks.json")
            print("Задача добавлена")

    elif choice == "2":
        if len(manager) == 0:
            print("Задач нет")
        else:
            sorted_tasks = manager.sort_tasks()
            for task in sorted_tasks:
                print(task)

    elif choice == "3":
        task_id = read_int("Номер задачи: ")
        if manager.mark_done(task_id):
            save_manager(manager, "tasks.json")
            print("Задача отмечена")
        else:
            print("Задача не найдена")

    elif choice == "4":
        task_id = read_int("Номер задачи: ")
        if manager.delete(task_id):
            save_manager(manager, "tasks.json")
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
            found = manager.sort_tasks(by, manager.filter_tasks(status, priority, word))
        except ValueError as error:
            print(f"Ошибка: {error}")
            continue

        if not found:
            print("Ничего не найдено")
        else:
            for task in found:
                print(task)

    elif choice == "0":
        print("До свидания!")
        break
    else:
        print("Неизвестная команда")
