import json


def write(name, data):
    with open(name, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


write("good_tasks.json", [
    {"id": 1, "title": "Купить хлеб", "priority": 2, "done": False},
    {"id": 2, "title": "Сдать отчёт", "priority": 1, "done": True},
])

write("mixed_tasks.json", [
    {"id": 1, "title": "Купить хлеб", "priority": 2, "done": False},
    {"id": 2, "title": "Сдать отчёт", "priority": 1, "done": True},
    {"id": 3, "title": "   ", "priority": 1, "done": False},
    {"id": 4, "title": "Позвонить маме", "priority": "3", "done": False},
    {"id": 2, "title": "Дубликат id", "priority": 1, "done": False},
    {"id": 5, "title": "Без done", "priority": 1},
    "просто строка",
    {"id": 7, "title": "Купить молоко", "priority": 1, "done": False},
])

write("not_list.json", {"a": 1})
write("empty_list.json", [])

with open("broken_tasks.json", "w", encoding="utf-8") as file:
    file.write('[{"id": 1')