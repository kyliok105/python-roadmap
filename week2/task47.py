import os

def get_files(folder):
    if not os.path.isdir(folder):
        return None
    result = []
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            result.append({"name": name, "size": size})
    return sorted(result, key=lambda f: f["name"].lower())

def find_files(files, text="", extension=None):
    result = list(files)
    if text:
        result = [f for f in result if text.lower() in f["name"].lower()]
    if extension is not None:
        result = [f for f in result if os.path.splitext(f["name"])[1].lstrip(".").lower() == extension.lower()]
    return result

def sort_files(files, by="name", reverse=False):
    if by == "name":
        return sorted(files, key=lambda f: f["name"].lower(), reverse=reverse)
    elif by == "size":
        return sorted(files, key=lambda f: f["size"], reverse=reverse)
    elif by == "extension":
        return sorted(files, key=lambda f: (os.path.splitext(f["name"])[1].lower(), f["name"].lower()), reverse=reverse)
    else:
        raise ValueError("неизвестный способ сортировки")

def format_size(size):
    if size < 1024:
        return f"{size} Б"
    elif size < 1024 * 1024:
        return f"{size / 1024:.1f} КБ"
    else:
        return f"{size/(1024 * 1024):.1f} МБ"

def main():
    folder = input("Папка: ")
    files = get_files(folder)
    if files is None:
        print("Папка не найдена")
        return
    else:
        name_include = input("Название содержит (Enter = любое): ")
        extension = input("Расширение без точки (Enter = любое): ")
        sort_by = input("Сортировка: (name/size/extension, Enter = name): ")
        is_reverse = input("По убыванию? (да/Enter = нет): ").lower()
        if extension == "":
            extension = None
        if is_reverse == "да":
            is_reverse = True
        else:
            is_reverse = False
        if sort_by == "":
            sort_by = "name"
        found = find_files(files, name_include, extension)
        try:
            found = sort_files(found, sort_by, is_reverse)
        except ValueError as error:
            print(f"Ошибка: {error}")
            return

        if not found:
            print("Файлов не найдено")
            return
        file_count = 0
        all_size = 0
        for f in found:
            print(f"{f["name"]} | {format_size(f["size"])}")
            file_count += 1
            all_size += f["size"]
        print(f"Найдено файлов: {file_count}, общий размер: {format_size(all_size)}")


if __name__ == "__main__":
    main()