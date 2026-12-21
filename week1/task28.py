def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


text = input("Введите текст: ")

if text.strip() == "":
    print("Ошибка: строка пуста")
elif is_palindrome(text):
    print("Палиндром")
else:
    print("Не палиндром")