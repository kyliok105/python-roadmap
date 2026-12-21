import os

while True:
    text = input("Введите текст: ")
    text_temp = text.lower().strip()
    if text_temp == "стоп":
        break
    elif text.strip() == "":
        continue
    else:
        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write(text.strip() + "\n")

count = 0
if os.path.exists("notes.txt"):
    with open("notes.txt", "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}. {line.strip()}")
            count = number

if count == 0:
    print("Заметок нет")