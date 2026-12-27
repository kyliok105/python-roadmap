from utils import read_int

def extract_words(text):
    text = text.lower()
    chars = [c if c.isalpha() else " " for c in text]
    return "".join(chars).split()

def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

def top_words(counts, n):
    if n < 1:
        return []
    pairs = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return pairs[:n]

def main():
    filename = input("Имя файла: ")
    n = read_int("Сколько слов показать: ")
    if n < 1:
        print("Ошибка: число должно быть больше нуля")
        return
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("Файл не найден")
        return
    except UnicodeDecodeError:
        print("Файл не в кодировке UTF-8")
        return
    except (PermissionError, IsADirectoryError):
        print("Нет доступа к файлу или это папка")
        return
    else:
        words = extract_words(text)
        if not words:
            print("Слов в файле нет")
            return

        counts = count_words(words)
        print(f"Всего слов: {len(words)}")
        print(f"Уникальных слов: {len(counts)}")
        print("Самые частые:")
        for word, count in top_words(counts, n):
            print(f"{word}: {count}")

if __name__ == "__main__":
    main()

