def high_priority(tasks):
    return [task for task in tasks if task["priority"] == 1]

def pending_titles(tasks):
    return [task["title"] for task in tasks if not task["done"]]

def done_count(tasks):
    done_tasks = [task for task in tasks if task["done"]]
    return len(done_tasks)

def titles_containing(tasks, word):
    return [task["title"] for task in tasks if word.lower() in task["title"].lower()]

tasks = [
    {"title": "Купить хлеб", "priority": 2, "done": False},
    {"title": "Сдать отчёт", "priority": 1, "done": True},
    {"title": "Позвонить маме", "priority": 3, "done": False},
    {"title": "Купить молоко", "priority": 1, "done": False},
]

print([t["title"] for t in high_priority(tasks)])
print(pending_titles(tasks))
print(done_count(tasks))
print(titles_containing(tasks, "купить"))
print(titles_containing(tasks, "КУПИТЬ"))
print(titles_containing(tasks, "отчёт"))
print(titles_containing(tasks, "нет"))
print(high_priority([]))
print(pending_titles([]))
print(done_count([]))
