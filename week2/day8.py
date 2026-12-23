import json
import utils

data = {"name": "Анна", "grades": [5, 4, 5]}

with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)

with open("data.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded == data)

try:
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    data = None
except json.JSONDecodeError:
    data = None

number = utils.read_int("Число: ")

if __name__ == "__main__":
    print(utils.read_int("Проверка: "))