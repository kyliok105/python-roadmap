def sort_by_priority(tasks, reverse=False):
    return sorted(tasks, key=lambda task: task["priority"], reverse=reverse)

def sort_by_title(tasks):
    return sorted(tasks, key=lambda task: task["title"].lower())

def pending_first(tasks):
    return sorted(tasks, key=lambda task: (task["done"], task["priority"]))



tasks = [
    {"title": "Купить хлеб", "priority": 2, "done": False},
    {"title": "Сдать отчёт", "priority": 1, "done": True},
    {"title": "Позвонить маме", "priority": 3, "done": False},
    {"title": "Купить молоко", "priority": 1, "done": False},
]

words = [
    {"title": "арбуз", "priority": 1, "done": False},
    {"title": "Банан", "priority": 1, "done": False},
    {"title": "вишня", "priority": 1, "done": False},
]

print([t["title"] for t in sort_by_priority(tasks)])
print([t["title"] for t in sort_by_priority(tasks, reverse=True)])
print([t["title"] for t in sort_by_title(tasks)])
print([t["title"] for t in sort_by_title(words)])
print([t["title"] for t in pending_first(tasks)])
print([t["title"] for t in sort_by_priority([])])
print([t["title"] for t in sort_by_title([])])
print([t["title"] for t in pending_first([])])
print([t["title"] for t in tasks])