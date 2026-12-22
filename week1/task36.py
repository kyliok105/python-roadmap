filename = input("Введите имя файла: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        result = file.read()
except FileNotFoundError:
    print("Файл не найден")
except UnicodeDecodeError:
    print("Файл не в кодировке UTF-8")
except (PermissionError, IsADirectoryError):
    print("Нет доступа к файлу или это папка")
else:
    if result == "":
        print("Файл пуст")
    else:
        print(result, end="")