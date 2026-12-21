text = input("Введите текст: ")

if text.strip() == "":
    print("Ошибка: строка пуста")
else:
    words = text.split()
    sentence_count = text.count(".") + text.count("!") + text.count("?")

    longest_word = ""
    for word in words:
        cleaned = word.strip(".,!?")
        if len(cleaned) > len(longest_word):
            longest_word = cleaned

    print(f"Символов: {len(text)}")
    print(f"Слов: {len(words)}")
    print(f"Предложений: {sentence_count}")
    print(f"Самое длинное слово: {longest_word}")