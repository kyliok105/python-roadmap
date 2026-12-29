from task49 import Task

print(isinstance(True, int))
print(isinstance(5, int))
print(isinstance(2.0, int))

def total(self, items=None):
    source = self.items if items is None else items
    return sum(source)

t = Task(1, "A", 1)
t.priority = 99
print(t)