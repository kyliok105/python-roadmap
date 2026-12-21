import os

name = input("Введите имя файла: ")
if not os.path.exists(name):
    print("Файл не найден")
else:
    strings_count = 0
    words_count = 0
    symbol_count = 0
    with open(name, "r", encoding="utf-8") as file:
        for line in file:
            strings_count += 1
            words_count += len(line.split())
            symbol_count += len(line.rstrip("\n"))

    print(f"Строк: {strings_count}\nСлов: {words_count}\nСимволов: {symbol_count}")
