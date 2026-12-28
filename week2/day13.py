class Task:
    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.done = False

    def mark_done(self):
        self.done = True

a = Task(1, "Купить хлеб")
b = Task(2, "Сдать отчёт")
print(a.title, b.title)

print(Task(1, "A") == Task(1, "A"))

class Bad:
    # def __init__(self, items=[]): не правильно
    #     self.items = items

    def __init__(self, items=None):
        self.items = [] if items is None else items

x = Bad(); y = Bad()
x.items.append(1)
print(y.items)

