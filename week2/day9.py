squares = [n * n for n in range(1, 6)]
print(squares)

squares = []
for n in range(1, 6):
    squares.append(n * n)

numbers = [1, 2, 3, 4, 5, 6]
evens = [n for n in numbers if n % 2 == 0]

words = ["кот", "лошадь", "пес"]
lengths = [len(w) for w in words if len(w) > 3]

labels = ["чётное" if n % 2 == 0 else "нечётное" for n in numbers]

lengths = {w: len(w) for w in words}
unique = {n % 3 for n in numbers}

tasks = [
    {"title": "купить хлеб", "priority": 2},
    {"title": "сдать отчёт", "priority": 1},
    {"title": "позвонить маме", "priority": 3},
]

by_priority = sorted(tasks, key=lambda task: task["priority"])

newest_first = sorted(tasks, key=lambda task: task["priority"], reverse=True)

numbers = [3, 1, 4]
print(sum(numbers), min(numbers), max(numbers))
print(any(n > 3 for n in numbers))
print(all(n > 0 for n in numbers))
