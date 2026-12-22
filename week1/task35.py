import os

def load_contacts(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            book = {}
            broken = 0
            for line in file:
                line = line.rstrip("\n")
                if line.strip() == "":
                    continue
                try:
                    name, phone = line.split(";")
                    if name == "" or phone == "":
                        raise ValueError
                except ValueError:
                    broken += 1
                else:
                    book[name] = phone
            return book, broken

    else:
        return ({}, 0)

filename = input("Введите имя файла: ")
book, broken = load_contacts(filename)
if book:
    for name, phone in book.items():
        print(f"{name}: {phone}")
else:
    print("Контактов нет")

if broken > 0:
    print(f"Пропущено повреждённых строк: {broken}")
