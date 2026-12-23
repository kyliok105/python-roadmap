import json

def save_data(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def load_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return None

students = [
    {"name": "Анна", "age": 20, "grades": [5, 4, 5]},
    {"name": "Борис", "age": 21, "grades": []},
]
save_data(students, "students.json")
loaded = load_data("students.json")
print(loaded == students)
print(load_data("nofile.json"))
print(load_data("broken.json"))
print(load_data("empty.json"))
print(load_data("list.json"))
print(load_data("list.json") is None)