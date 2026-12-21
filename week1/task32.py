import os

def add_contact(book, name, phone):
    if name in book:
        return False
    book[name] = phone
    return True

def find_contact(book, name):
    return book.get(name)

def delete_contact(book, name):
    if name in book:
        del book[name]
        return True
    return False

def show_all(book):
    result = []
    for name, phone in book.items():
        result.append(f"{name}: {phone}")
    return result

def load_contacts(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            book = {}
            for line in file:
                if line.strip() == "":
                    continue
                else:
                    book[line.rstrip("\n").split(";")[0]] = line.rstrip("\n").split(";")[1]
            return book

    else:
        return {}

def save_contacts(book, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for key, value in book.items():
            file.write(f"{key};{value}\n")


phone_book = load_contacts("contacts.txt")

while True:
    print("\n1. Добавить контакт\n2. Найти контакт\n3. Удалить контакт\n4. Показать все\n0. Выйти")
    choice = input("\nВыберите пункт: ")

    if choice == "1":
        name = input("Введите имя: ")
        phone = input("Введите телефон: ")
        if add_contact(phone_book, name, phone):
            print("Контакт добавлен")
        else:
            print("Такой контакт уже существует")

    elif choice == "2":
        name = input("Введите имя: ")
        phone = find_contact(phone_book, name)
        if phone is None:
            print("Контакт не найден")
        else:
            print(f"{name}: {phone}")

    elif choice == "3":
        name = input("Введите имя: ")
        if delete_contact(phone_book, name):
            print("Контакт удалён")
        else:
            print("Контакт не найден")

    elif choice == "4":
        contacts = show_all(phone_book)
        if contacts:
            for line in contacts:
                print(line)
        else:
            print("Книга пуста")

    elif choice == "0":
        save_contacts(phone_book, "contacts.txt")
        print("До свидания!")
        break

    else:
        print("Неизвестная команда")