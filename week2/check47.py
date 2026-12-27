from task47 import get_files, find_files, sort_files, format_size


def names(lst):
    return [f["name"] for f in lst]


files = get_files("demo_folder")

print("--- get_files ---")
print(names(files), "| ожидается ['Archive.zip', 'data.TXT', 'notes.txt', 'photo.jpg', 'report.txt', 'script.py']")
print([f["size"] for f in files], "| ожидается [500, 50, 5, 2048, 100, 8]")
print(get_files("empty_folder"), "| ожидается []")
print(get_files("nofolder") is None, "| ожидается True")
print(get_files("demo_folder/report.txt") is None, "| ожидается True")

print("--- find_files ---")
print(names(find_files(files, "")), "| ожидается все шесть")
print(names(find_files(files, "o")), "| ожидается ['notes.txt', 'photo.jpg', 'report.txt']")
print(names(find_files(files, "NOTES")), "| ожидается ['notes.txt']")
print(names(find_files(files, "txt")), "| ожидается ['data.TXT', 'notes.txt', 'report.txt']")
print(names(find_files(files, "", extension="txt")), "| ожидается ['data.TXT', 'notes.txt', 'report.txt']")
print(names(find_files(files, "", extension="TXT")), "| ожидается ['data.TXT', 'notes.txt', 'report.txt']")
print(names(find_files(files, "r", extension="txt")), "| ожидается ['report.txt']")
print(names(find_files(files, "", extension="py")), "| ожидается ['script.py']")
print(names(find_files(files, "zzz")), "| ожидается []")
print(find_files(files) is files, "| ожидается False")

print("--- sort_files ---")
print(names(sort_files(list(reversed(files)))), "| ожидается ['Archive.zip', 'data.TXT', 'notes.txt', 'photo.jpg', 'report.txt', 'script.py']")
print(names(sort_files(files, by="size")), "| ожидается ['notes.txt', 'script.py', 'data.TXT', 'report.txt', 'Archive.zip', 'photo.jpg']")
print(names(sort_files(files, by="size", reverse=True)), "| ожидается ['photo.jpg', 'Archive.zip', 'report.txt', 'data.TXT', 'script.py', 'notes.txt']")
print(names(sort_files(files, by="extension")), "| ожидается ['photo.jpg', 'script.py', 'data.TXT', 'notes.txt', 'report.txt', 'Archive.zip']")
print(names(sort_files(files, by="name", reverse=True)), "| ожидается ['script.py', 'report.txt', 'photo.jpg', 'notes.txt', 'data.TXT', 'Archive.zip']")
print(sort_files([]), "| ожидается []")

try:
    sort_files(files, by="xxx")
except ValueError as error:
    print(error, "| ожидается: неизвестный способ сортировки")

print(names(files), "| ожидается как в начале: исходный список не изменился")

print("--- format_size ---")
print(format_size(0), format_size(5), format_size(1023), "| ожидается 0 Б 5 Б 1023 Б")
print(format_size(1024), format_size(1536), format_size(2048), format_size(2711), "| ожидается 1.0 КБ 1.5 КБ 2.0 КБ 2.6 КБ")
print(format_size(1048576), format_size(1572864), format_size(5242880), "| ожидается 1.0 МБ 1.5 МБ 5.0 МБ")