rules = ["1", "2", "3", "4", "0"]
phone_book = {}

while True:
    print("\n1. Добавить контакт \n2. Найти контакт \n3. Удалить контакт \n4. Показать все \n0. Выйти")
    user = input("\nВыберите вариант(1, 2, 3, 4, 0): ")
    if user in rules:
        if user == "1":
            name = input("Введите имя: ")
            phone = input("Введите телефон: ")
            if name not in phone_book.keys():
                phone_book[name] = phone
                print("Контакт добавлен")
            else:
                print("Такой контакт уже существует")

        if user == "2":
            name = input("Введите имя контакта: ")
            if name in phone_book.keys():
                print("Контакт найден")
                print(f"{name}: {phone_book[name]}")
            else:
                print("Контакт не найден")

        if user == "3":
            name = input("Введите имя контакта: ")
            if name in phone_book.keys():
                del phone_book[name]
                print("Контакт удалён")
            else:
                print("Контакт не найден")

        if user == "4":
            if phone_book != {}:
                for key, value in phone_book.items():
                    print(f"{key}: {value}")
            else:
                print("Книга пуста")

        if user == "0":
            print("До свидания!")
            break
    else:
        print("Неизвестная команда")